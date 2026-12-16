import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

/** Exercise selection and identity binding using generated Core export rows. */
public class CoreExportSelectionTest {
    static final String KEY = "source_row_1.LogP.largest_with_reversal";
    static final String TARGET = "source_row_1.LogP.target_identity_with_observations";
    static final String FIRST = "source_row_1.LogP.neighbor_4";
    static final String SECOND = "source_row_1.LogP.neighbor_5";
    static final String HEADER = String.join("\t", DocumentInvestigation.CORE_FIELDS);
    static final String QUESTION = "What does the original record give, and how do the materials compare?";
    static String[] contrast(String id, int order, int rank, String role) {
        return new String[] {KEY,id,"Neighbor " + rank,QUESTION,"1","LogP","largest_with_reversal",
            Integer.toString(order),role,Integer.toString(rank),"CAS"+rank,"DTX"+rank,
            rank==4?"-0.78":"-0.22",rank==4?"-0.02":"-0.33","4","rank_4_minus_rank_5","-0.56","+0.31"};
    }
    static void require(boolean ok, String why) { if (!ok) throw new AssertionError(why); }

    static void expectReject(Path p, String data, String id, String why) throws Exception {
        Files.writeString(p,data);
        try { DocumentInvestigation.selectCore(p,id); }
        catch (IllegalArgumentException ex) {
            require(ex.getMessage().contains(why),ex.getMessage()); return;
        }
        throw new AssertionError("Expected rejection: "+why);
    }
    static String cells(String row, String... pairs) {
        String[] values = row.split("\t", -1);
        for (int i = 0; i < pairs.length; i += 2)
            values[DocumentInvestigation.CORE_FIELDS.indexOf(pairs[i])] = pairs[i+1];
        return String.join("\t",values);
    }

    static String table(String... rows) {
        return HEADER + "\n" + String.join("\n",rows) + "\n";
    }

    static void checkGroupShapes(Path export, String a, String b, String neighbor) throws Exception {
        for (String field : List.of("comparison_direction", "observed_difference", "stored_difference"))
            expectReject(export, table(cells(a,field,""),cells(b,field,"")), KEY, "Missing Core contrast field: " + field);
        expectReject(export,table(a),KEY,"requires 2 records");
        expectReject(export,table(cells(a,"largest_error_rank","1"),cells(b,"largest_error_rank","1")),KEY,"must identify");
        expectReject(export,table(cells(a,"stored_value",""),b),KEY,"Missing Core stored_value");
        String target = cells(neighbor,"record_order","1","record_id","source_row_1.LogP.target","record_role","target",
            "neighbor_rank","","stored_value","");
        Files.writeString(export,table(target,cells(neighbor,"stored_value","")));
        require(DocumentInvestigation.selectCore(export,TARGET).data().size()==2,"A matched neighbor may lack a stored prediction");
        expectReject(export,table(target),TARGET,"requires 2 records");
        expectReject(export,table(target,cells(neighbor,"record_role","target")),TARGET,"roles disagree");
        expectReject(export,table(target,cells(neighbor,"observed_value","")),TARGET,"Missing Core observed_value");
        expectReject(export,table(cells(target,"stored_value","0.1"),neighbor),TARGET,"target record must have no stored");
        String singleTrigger = "largest_without_overlap", singleKey = "source_row_1.LogP." + singleTrigger;
        String single = cells(a,"trigger",singleTrigger,"finding_id",singleKey,"record_role","largest_error_neighbor",
            "comparison_direction","","observed_difference","","stored_difference","");
        Files.writeString(export,table(single));
        require(DocumentInvestigation.selectCore(export,singleKey).data().size()==1,"Largest-only finding");
        expectReject(export,table(cells(single,"record_role","minuend")),singleKey,"roles disagree");
        expectReject(export,table(cells(single,"largest_error_rank","")),singleKey,"must identify");
        expectReject(export,table(cells(single,"observed_difference","1")),singleKey,"Unexpected Core contrast field");
        expectReject(export,table(single,cells(single,"record_order","2","record_id",SECOND,"neighbor_rank","5")),
            singleKey,"requires 1 record");
        String reversalTrigger="reversal_without_overlap", reversalKey="source_row_1.LogP." + reversalTrigger;
        String first=cells(a,"trigger",reversalTrigger,"finding_id",reversalKey,"largest_error_rank","");
        String second=cells(b,"trigger",reversalTrigger,"finding_id",reversalKey,"largest_error_rank","");
        Files.writeString(export,table(first,second));
        require(DocumentInvestigation.selectCore(export,reversalKey).data().size()==2,"Reversal-only finding");
        expectReject(export,table(first),reversalKey,"requires 2 records");
        expectReject(export,table(cells(first,"largest_error_rank","4"),cells(second,"largest_error_rank","4")),
            reversalKey,"Unexpected Core largest_error_rank");
        expectReject(export,table(cells(single,"trigger","unknown","finding_id","source_row_1.LogP.unknown")),
            "source_row_1.LogP.unknown","Unsupported Core finding trigger");
    }

    public static void main(String[] args) throws Exception {
        Path dir = Files.createTempDirectory(Path.of(args[0]),"core-selection-");
        Path export = dir.resolve("core.tsv"), selection=dir.resolve("selected.tsv"), excerpts=dir.resolve("excerpts.tsv");
        String a=String.join("\t",contrast(FIRST,1,4,"minuend")), b=String.join("\t",contrast(SECOND,2,5,"subtrahend"));
        String other=String.join("\t",TARGET,"source_row_1.LogP.neighbor_1","Distinct record","A different question",
            "1","LogP","target_identity_with_observations","2","matched_neighbor","1","CAS1","DTX1","0","0","","","","");
        String file="\uFEFF"+HEADER+"\r\n"+b+"\r\n"+other+"\r\n"+a+"\r\n";
        Files.writeString(export,file);
        Files.writeString(excerpts,DocumentInvestigation.EXCERPTS+"\n");
        DocumentInvestigation.run(new String[]{"project-core",export.toString(),KEY,selection.toString()});
        String projected=Files.readString(selection);
        require(projected.equals(HEADER+"\n"+a+"\n"+b+"\n"),"Selected rows are incomplete or out of Core order");
        var request=DocumentInvestigation.prepare(DocumentInvestigation.readCase(selection,excerpts));
        for (String term : List.of(FIRST, SECOND, QUESTION,"\"record_role\":\"minuend\"","\"comparison_direction\":\"rank_4_minus_rank_5\"",
                "\"observed_difference\":\"-0.56\"","\"stored_difference\":\"+0.31\""))
            require(request.json().contains(term),"Missing Core datum: "+term);
        require(!request.json().contains("neighbor_1") && !request.json().contains(TARGET),"Unselected finding leaked into request");
        Files.writeString(selection,projected.replace("DTX4","new-identifier"));
        var changed=DocumentInvestigation.prepare(DocumentInvestigation.readCase(selection,excerpts));
        require(!request.hash().equals(changed.hash()),"Changed record identity kept request hash");
        expectReject(export,file,null,"Multiple Core findings");
        expectReject(export,file,"absent","not found");
        expectReject(export,file+a+"\n",KEY,"Duplicate Core record ID");
        expectReject(export,file.replace("\t2\tsubtrahend","\t1\tsubtrahend"),KEY,"Duplicate Core record order");
        expectReject(export,file.replace(b,b.replace("+0.31","-0.31")),KEY,"Inconsistent Core finding");
        expectReject(export,file.replace("record_role","bad_column"),KEY,"Unsupported Core");
        expectReject(export,file.replace("rank_4_minus_rank_5","rank_5_minus_rank_4"),KEY,"direction and ordered ranks");
        expectReject(export,file.replace(b,b.replace(SECOND,"source_row_1.LogP.neighbor_7")),KEY,"record ID and neighbor rank");
        expectReject(export,file.replace("\t1\tminuend","\t1\tsubtrahend"),KEY,"roles disagree");
        require(DocumentInvestigation.coreCells("\"he said \"\"sample\"\"\"\t\"quoted\"").equals(List.of("he said \"sample\"","quoted")),"Quoted fields");
        checkGroupShapes(export,a,b,other);
        System.out.println("Core projection passed selection, identity binding and completeness tests for all four finding shapes.");
    }
}

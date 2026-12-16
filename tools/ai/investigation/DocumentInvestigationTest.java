import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/** Synthetic extraction-contract fixtures, independent of any chemical or provider. */
public class DocumentInvestigationTest {
    static void require(boolean ok, String why) { if (!ok) throw new AssertionError(why); }

    static void rejected(DocumentInvestigation.Case context, DocumentInvestigation.Request request, Path file,
                         String response, String reason) throws Exception {
        Files.writeString(file, response);
        try { DocumentInvestigation.validate(context, request, file); }
        catch (IllegalArgumentException e) {
            require(e.getMessage().contains(reason), "Unexpected rejection: " + e.getMessage());
            return;
        }
        throw new AssertionError("Accepted invalid fixture; expected " + reason);
    }

    public static void main(String[] args) throws Exception {
        Path dir = Files.createTempDirectory(Path.of(args[0]), "doc-check-");
        Path finding = dir.resolve("finding.tsv"), excerpts = dir.resolve("excerpts.tsv"), replay = dir.resolve("response.tsv");
        try {
            Files.writeString(finding, DocumentInvestigation.FINDING + "\nF\tR1\tRecord A\tInspect both records.\nF\tR2\tRecord B\tInspect both records.\n");
            String source = DocumentInvestigation.EXCERPTS + "\nR1\tD1\tp. 2, table A, observation\treported_value\t< -0.78\n"
                + "R2\tD2\tp. 4, method\tmeasurement_method\tMethod X.\n";
            Files.writeString(excerpts, source);
            var context = DocumentInvestigation.readCase(finding, excerpts);
            var request = DocumentInvestigation.prepare(context);
            List<String> answers = new ArrayList<>();
            for (var record : context.records().keySet()) for (String field : DocumentInvestigation.FIELDS) {
                String tail = "missing\t\t\t\t";
                if (record.equals("R1") && field.equals("reported_value")) tail = "supported\t< -0.78\tD1\tp. 2, table A, observation\t< -0.78";
                if (record.equals("R2") && field.equals("measurement_method")) tail = "supported\tMethod X\tD2\tp. 4, method\tMethod X.";
                answers.add(String.join("\t", request.hash(), record, field, tail));
            }
            String good = DocumentInvestigation.RESPONSE + "\n" + String.join("\n", answers) + "\n";
            Files.writeString(replay, good);
            require(DocumentInvestigation.validate(context,request,replay).equals(good), "Valid replay differs");
            rejected(context, request, replay, good.replace("\tD1\t", "\tD2\t"), "outside the selected");
            rejected(context, request, replay, good.replace("\tR1\treported_value\t", "\tR2\treported_value\t"), "outside the selected");
            rejected(context, request, replay, good.replace("\tR1\treported_value\t", "\tR1\ttemperature\t")
                .replace("\tR1\ttemperature\tmissing", "\tR1\treported_value\tmissing"), "outside the selected");
            rejected(context, request, replay, good.replace("p. 2, table A, observation", "p. 3"), "outside the selected");
            rejected(context, request, replay, good.replace("\tMethod X.\n", "\tInvented Method X.\n"), "outside the selected");
            rejected(context, request, replay, good.replace("\tMethod X\tD2", "\tMethod Y\tD2"), "complete verbatim value");
            rejected(context, request, replay, good.replace("\t< -0.78\tD1", "\t-0.78\tD1"), "complete verbatim value");
            rejected(context, request, replay, good.replace("\t< -0.78\tD1", "\t< -0.7\tD1"), "complete verbatim value");
            rejected(context, request, replay, good.replace("\t< -0.78\tD1", "\t0.78\tD1"), "complete verbatim value");
            rejected(context, request, replay, good.replace("missing\t\t\t\t", "missing\textra\t\t\t"), "Missing fields");
            rejected(context, request, replay, good.replace(answers.get(6), answers.get(0)), "Duplicate answer");
            rejected(context, request, replay, good.replace(answers.get(6)+"\n",""), "Incomplete response");
            rejected(context, request, replay, good.replace("\t< -0.78\tD1", "\t.78\tD1"), "complete verbatim value");
            rejected(context, request, replay, good.replace("\t< -0.78\tD1\tp. 2, table A, observation\t< -0.78", "\t.78\tD1\tp. 2, table A, observation\t.78"), "outside the selected");
            for (String[] pair : new String[][] {
                {"-0.78", ".78"}, {".78", "78"}, {"- .78", ".78"}, {"- 0.78", "0.78"},
                {"− 0.78", "0.78"}, {"+ 0.78", "0.78"}, {"<= - 0.78", "- 0.78"}, {"2.3E-4", "2.3"},
                {"2.3E-4", "-4"}, {"<= 0.78", "<"}
            }) require(!DocumentInvestigation.verbatimSpan(pair[0], pair[1]), "Clipped numeric token: " + pair[1]);
            for (String literal : List.of("-0.78", ".78", "- .78", "+ 0.78", "− 0.78", "<= - 0.78", "2.3E-4")) {
                require(DocumentInvestigation.verbatimSpan("Reported: " + literal + ".",literal), "Rejected intact number: " + literal);
            }
            require(DocumentInvestigation.verbatimSpan("Initial: -0.78, replicate: .78", ".78"), "Rejected second intact occurrence");
            Files.writeString(excerpts, source.replace("p. 2,", "p. 9,"));
            var changed = DocumentInvestigation.readCase(finding, excerpts);
            rejected(changed, DocumentInvestigation.prepare(changed), replay, good, "different request");
            Files.writeString(excerpts, DocumentInvestigation.EXCERPTS + "\n");
            var empty = DocumentInvestigation.readCase(finding, excerpts);
            require(DocumentInvestigation.prepare(empty).json().contains("\"selected_excerpts\":[]"), "Empty selection failed");
            System.out.println("Passed valid replay, 15 rejection checks, 18 numeric-boundary checks and empty-selection preparation.");
        } finally {
            Files.deleteIfExists(replay); Files.deleteIfExists(excerpts); Files.deleteIfExists(finding); Files.delete(dir);
        }
    }
}

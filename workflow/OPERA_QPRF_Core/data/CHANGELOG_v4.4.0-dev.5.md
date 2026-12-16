Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# Changes in v4.4.0-dev.5

- Added three optional Advanced online GUI controls: cache policy, maximum-age presets and a custom filename. Original controls and defaults are preserved; root input component stays accessible on the main canvas.
- Exported all three cache variables from the component, preserving the prior seven-variable interface. CLI parameters and routing remain unchanged.
- Bundled the small cache-choice table relative to the current workflow data area. It is read as Strings with a fixed comma delimiter; the selected age is converted to Integer using a native Rule Engine Variable.
- Placed a concise online units/Δ legend before the neighbor table without enlarging the introduction materially (227vs225characters).
- Grouped online neighbor headings with their first identity paragraph; kept the remaining context splittable and offline content unchanged.
- Audited Expression6002. Its162expressions in dev.3/dev.4 differed only in version labels; no evidence supported a performance rewrite. Current build changes only the online intro literal, plus version labels, within that stage.

No new chemistry, similarity, salt or descriptor calculations, online requests, cache schema changes, native report views or report captures are added. Five lightweight GUI-only nodes are added. No runtime script is added.

Validation limit: the custom filename String Input factory is verified, but its minimal saved value key remains inferred and requires native KNIME5.4 import/dialog testing. Current native GUI/pagination/performance is not claimed.

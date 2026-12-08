// apps/studio/sanity.cli.ts — cấu hình cho lệnh `sanity dev | build | deploy | dataset ...`
import { defineCliConfig } from "sanity/cli";

export default defineCliConfig({
  api: { projectId: "1tukyhzu", dataset: "production" },
  // `npm run deploy` đưa Studio lên https://lydata.sanity.studio (hosting miễn phí của Sanity).
  studioHost: "lydata",
  deployment: { autoUpdates: true },
});

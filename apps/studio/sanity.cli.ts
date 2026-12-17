// apps/studio/sanity.cli.ts — cấu hình cho lệnh `sanity dev | build | deploy | dataset ...`
import { defineCliConfig } from "sanity/cli";

export default defineCliConfig({
  api: { projectId: "1tukyhzu", dataset: "production" },
  // `npm run deploy` đưa Studio lên https://lydata.sanity.studio (hosting miễn phí của Sanity).
  studioHost: "lydata",
  // Tắt tự cập nhật: Studio giữ đúng phiên bản trong package.json. (Bật lên thì Sanity 4.x
  // đòi gói @sanity/vision mà Studio này không dùng -> lỗi "Failed to parse installed version".)
  deployment: { autoUpdates: false },
});

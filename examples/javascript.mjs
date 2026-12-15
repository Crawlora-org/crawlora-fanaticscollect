import { FanaticsCollectClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FanaticsCollectClient({ apiKey });

  const auctions = await client.auctions({  });
  console.log("auctions", auctions);
  const soldItems = await client.soldItems({ title: "aaron judge" });
  console.log("soldItems", soldItems);

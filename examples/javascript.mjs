import { ShopeeClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ShopeeClient({ apiKey });

  const categories = await client.categories({ region: "sg" });
  console.log("categories", categories);
  const suggest = await client.suggest({ region: "sg", keyword: "headphones" });
  console.log("suggest", suggest);

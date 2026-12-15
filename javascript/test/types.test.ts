import { ShopeeClient } from "../src/index.js";

const client = new ShopeeClient({ apiKey: "test-key" });
void client.categoryDetail({"catids": "sample"});
void client.request("shopee-category-detail", {"catids": "sample"});
const streamResponse: Promise<Response> = client.request("shopee-category-detail", {"catids": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("shopee-category-detail", {"catids": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryDetail({"catids": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("shopee-category-detail", {"region": "my", "catids": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("shopee-category-detail", {"catids": "sample"}, { responseType: "text" });
void rawText;


void client.banners();
void client.request("shopee-banners");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryDetail();

import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ShopeeClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-shopee-js/0.1.0" });
    this["banners"] = (...args) => this.request("shopee-banners", ...args);
    this["categories"] = (...args) => this.request("shopee-categories", ...args);
    this["categoryDetail"] = (...args) => this.request("shopee-category-detail", ...args);
    this["flashSale"] = (...args) => this.request("shopee-flash-sale", ...args);
    this["footer"] = (...args) => this.request("shopee-footer", ...args);
    this["home"] = (...args) => this.request("shopee-home", ...args);
    this["homeCategories"] = (...args) => this.request("shopee-home-categories", ...args);
    this["locationFilters"] = (...args) => this.request("shopee-location-filters", ...args);
    this["mallCategories"] = (...args) => this.request("shopee-mall-categories", ...args);
    this["prefills"] = (...args) => this.request("shopee-prefills", ...args);
    this["searchFilters"] = (...args) => this.request("shopee-search-filters", ...args);
    this["searchHints"] = (...args) => this.request("shopee-search-hints", ...args);
    this["shopInfo"] = (...args) => this.request("shopee-shop-info", ...args);
    this["shops"] = (...args) => this.request("shopee-shops", ...args);
    this["suggest"] = (...args) => this.request("shopee-suggest", ...args);
  }
}

export { ShopeeClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ShopeeClient;

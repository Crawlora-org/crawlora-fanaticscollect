import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FanaticsCollectClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-fanaticscollect-js/0.1.0" });
    this["auctions"] = (...args) => this.request("fanaticscollect-auctions", ...args);
    this["categories"] = (...args) => this.request("fanaticscollect-categories", ...args);
    this["instantPackRelease"] = (...args) => this.request("fanaticscollect-instant-pack-release", ...args);
    this["instantPackReleases"] = (...args) => this.request("fanaticscollect-instant-pack-releases", ...args);
    this["instantRipsCategories"] = (...args) => this.request("fanaticscollect-instant-rips-categories", ...args);
    this["instantRipsPackCategories"] = (...args) => this.request("fanaticscollect-instant-rips-pack-categories", ...args);
    this["instantRipsPackChecklist"] = (...args) => this.request("fanaticscollect-instant-rips-pack-checklist", ...args);
    this["instantRipsPacks"] = (...args) => this.request("fanaticscollect-instant-rips-packs", ...args);
    this["recentlyRipped"] = (...args) => this.request("fanaticscollect-recently-ripped", ...args);
    this["listing"] = (...args) => this.request("fanaticscollect-listing", ...args);
    this["newsroom"] = (...args) => this.request("fanaticscollect-newsroom", ...args);
    this["newsroomFilters"] = (...args) => this.request("fanaticscollect-newsroom-filters", ...args);
    this["search"] = (...args) => this.request("fanaticscollect-search", ...args);
    this["soldItems"] = (...args) => this.request("fanaticscollect-sold-items", ...args);
    this["trendingSearches"] = (...args) => this.request("fanaticscollect-trending-searches", ...args);
  }
}

export { FanaticsCollectClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default FanaticsCollectClient;

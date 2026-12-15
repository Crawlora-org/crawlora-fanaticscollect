import { FanaticsCollectClient } from "../src/index.js";

const client = new FanaticsCollectClient({ apiKey: "test-key" });
void client.instantPackRelease({"checklist_id": "sample"});
void client.request("fanaticscollect-instant-pack-release", {"checklist_id": "sample"});
const streamResponse: Promise<Response> = client.request("fanaticscollect-instant-pack-release", {"checklist_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("fanaticscollect-instant-pack-release", {"checklist_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.instantPackRelease({"checklist_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("fanaticscollect-instant-pack-release", {"checklist_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("fanaticscollect-instant-pack-release", {"checklist_id": "sample"}, { responseType: "text" });
void rawText;


void client.auctions();
void client.request("fanaticscollect-auctions");
// @ts-expect-error The selected operation requires its documented params.
void client.instantPackRelease();

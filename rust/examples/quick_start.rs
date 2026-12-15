use crawlora_fanaticscollect::{
    Client, FanaticscollectAuctionsParams, ModelFanaticscollectAuctionsResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.fanaticscollect.auctions(Default::default()).await?;
    let data: ModelFanaticscollectAuctionsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

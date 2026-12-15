use crawlora_shopee::{Client, ModelShopeeCategoriesResponseDoc, ShopeeCategoriesParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .shopee
        .categories(ShopeeCategoriesParams {
            region: Some("sg".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelShopeeCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

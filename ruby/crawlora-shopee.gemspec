require_relative "lib/crawlora/shopee/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-shopee"
  spec.version = Crawlora::Shopee::VERSION
  spec.summary = "Shopee API client for Crawlora (15 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Shopee API. Access regional storefronts, categories, flash sales, shop discovery, and search hints. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-shopee", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-shopee/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

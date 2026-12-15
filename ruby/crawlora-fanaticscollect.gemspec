require_relative "lib/crawlora/fanaticscollect/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-fanaticscollect"
  spec.version = Crawlora::Fanaticscollect::VERSION
  spec.summary = "Fanatics Collect API client for Crawlora (15 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Fanatics Collect API. Access collectible auctions and listings, sold items, and Instant Rips packs and releases. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-fanaticscollect", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

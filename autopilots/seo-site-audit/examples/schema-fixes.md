# Structured data (SIMULATED; current markup not inspected)

- Product pages: Product + Offer (name, image, sku, price, priceCurrency, availability) and aggregateRating only if real reviews are shown.
- Homepage: Organization and WebSite.
- Breadcrumbs: BreadcrumbList on collection and product pages.
- Blog: Article with headline, image, datePublished, author.
- Do not add FAQPage expecting rich results (schema skill: FAQ no longer earns Google rich results).
Example:
```json
{"@context":"https://schema.org","@type":"Product","name":"Harbor 7-speed","image":"https://www.northwind-bikes.example/img/harbor.jpg","sku":"HB7","offers":{"@type":"Offer","price":"429.00","priceCurrency":"EUR","availability":"https://schema.org/InStock"}}
```
Validate with Rich Results Test after deploy.

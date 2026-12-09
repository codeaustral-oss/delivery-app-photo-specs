# 2027 Global Delivery App Food Photo Spec Matrix & AI Policy Benchmark

Canonical: https://foodphoto.ai/2027-delivery-photo-benchmark/
JSON Dataset: https://foodphoto.ai/2027-delivery-photo-benchmark.json
Last Verified: 2026-12-08
Published by: FoodPhoto.ai (CodeAustral LLC)

> Primary-source reference comparing image dimensions, aspect ratios, file limits, and AI-image policies across 24 major global & regional food delivery apps, Google Business Profile, and Instagram for 2027 restaurant menus. Available in 12 languages.

## Platform Specification & Policy Matrix

| Platform | Regions | Aspect Ratio | Recommended Size | Formats | Max Size | 2027 Policy & Notes |
|---|---|---|---|---|---|---|
| Uber Eats | US, LATAM, Europe, APAC | 3:2 / 5:4 | 1200 × 800 px | JPG, PNG, WEBP | 10 MB | Allows enhanced real dish photos that accurately represent the served item; rejects stock or misleading imagery. |
| DoorDash | US, APAC | 16:9 | 1400 × 800 px | JPG, PNG | 2 MB | Requires accurate representation of the actual dish served; photographed items see up to 44% more monthly sales (DoorDash Merchant Learning Center). |
| Grubhub | US | 3:2 | 1200 × 800 px | JPG, PNG | 5 MB | Requires clear, well-lit, unwatermarked photos matching the actual menu item. |
| iFood | LATAM | 1:1 | 1200 × 1200 px | JPG, PNG, HEIC | 10 MB | Requires real dish representation with clean framing and zero promotional text overlays on item thumbnails. |
| Rappi | LATAM | 1:1 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires crisp, centered dish photography with clean surfaces and honest portion sizes. |
| PedidosYa | LATAM | 1:1 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires clean, recognizable dish photos without watermarks or collage borders. |
| DiDi Food | LATAM | 1:1 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires bright, centered square dish photos matching the real portion with no promotional text. |
| Glovo | Europe | 1:1 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires clear, high-contrast dish photos matching the delivered portion. |
| Just Eat / Takeaway | Europe | 3:2 / 16:9 | 1200 × 800 px | JPG, PNG | 10 MB | Requires accurate, unwatermarked dish photos without promo overlays or borrowed stock imagery. |
| Lieferando | Europe | 3:2 / 16:9 | 1200 × 800 px | JPG, PNG | 10 MB | Requires clear, honest German and Austrian menu photography matching served portions without borders. |
| Talabat | MENA | 1:1 | 1000 × 1000 px | JPG, PNG | 5 MB | Requires unwatermarked, bright dish images with safe square margins for mobile feed thumbnails. |
| Noon Food | MENA | 1:1 | 1000 × 1000 px | JPG, PNG | 5 MB | Requires clean, high-contrast square thumbnails accurately showing the delivered dish. |
| Jahez / HungerStation | MENA | 1:1 | 1000 × 1000 px | JPG, PNG | 5 MB | Requires bright, unwatermarked dish photos with safe square margins for mobile ordering feeds. |
| Yemeksepeti | Turkey | 1:1 / 4:3 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires clear Turkish menu dish photography without logos, borders, or misleading stock photos. |
| GetirYemek / Trendyol Go | Turkey | 1:1 | 1080 × 1080 px | JPG, PNG | 5 MB | Requires centered, well-lit square thumbnails accurately representing the restaurant serving. |
| Swiggy | India | 1:1 | 1024 × 1024 px | JPG, PNG | 5 MB | Requires distinct, sharp dish photography without text overlays or watermarks. |
| Demae-can (出前館) | East Asia | 4:3 / 1:1 | 1200 × 900 px | JPG, PNG | 5 MB | Requires appetizing, accurate Japanese menu photography matching the delivered dish without text clutter. |
| Meituan (美团外卖) & Ele.me (饿了么) | East Asia | 1:1 / 4:3 | 1000 × 1000 px | JPG, PNG | 5 MB | Requires sharp, high-contrast dish thumbnails with honest portions and no cluttered collages. |
| Baemin (배달의민족) & Coupang Eats | East Asia | 4:3 / 1:1 | 1200 × 900 px | JPG, PNG | 5 MB | Requires clean, appetizing Korean menu photography matching the real serving without watermarks. |
| Deliveroo | Europe, MENA | 3:2 | 1200 × 800 px | JPG, PNG | 10 MB | Restricted: Deliveroo bans AI-generated menu images. Upload your own original photograph on Deliveroo; use FoodPhoto for your website, Instagram, QR menu, and print. |
| Wolt | Europe | 16:9 / 3:2 | 1200 × 800 px | JPG, PNG | 10 MB | Restricted: Wolt prohibits AI-generated menu imagery. Shoot original photos for Wolt; use FoodPhoto for your own direct menu, social, and ad channels. |
| Zomato | India | 1:1 | 1000 × 1000 px | JPG, PNG | 5 MB | Restricted: Zomato bans AI-generated food images on listings. Use real photos on Zomato and FoodPhoto for your website, Instagram, QR menu, and print. |
| Google Business Profile | US, LATAM, Europe, MENA, Turkey, India, East Asia, APAC | 4:3 | 1200 × 900 px | JPG, PNG | 5 MB | Asks for authentic photos without significant alterations or heavy filters that misrepresent the venue or dish. |
| Instagram (Feed / Portrait / Story) | US, LATAM, Europe, MENA, Turkey, India, East Asia, APAC | 1:1, 4:5, 9:16 | 1080×1080, 1080×1350, 1080×1920 | JPG, PNG | 30 MB | Allows commercial studio-styled dish photos and dish videos; 4:5 portrait maximizes feed screen height. |

## Key Findings for 2027 Restaurant Operators

1. **Multi-ratio framing prevents crop rejections:** Shooting with ~20% margin around the plate lets one real phone photo cleanly export to 16:9 (DoorDash), 3:2 (Uber Eats, Grubhub, Just Eat, Lieferando), 4:3 (Google Business Profile, Demae-can, Baemin), 1:1 (iFood, Rappi, PedidosYa, DiDi Food, Glovo, Talabat, Noon Food, Jahez, Yemeksepeti, GetirYemek, Swiggy, Meituan), and 4:5 / 9:16 (Instagram).
2. **Platform AI policies are split:** Deliveroo, Wolt, and Zomato prohibit AI-generated menu images on their listings; Google Business Profile asks for photos without significant alterations. Restaurants should upload original photos on restricted apps and deploy FoodPhoto's hospitality photography studio across compliant apps, websites, Instagram, QR menus, and print.
3. **Commercial impact:** DoorDash's Merchant Learning Center reports menu items with photos earn up to 44% more monthly sales than items without.

## How Delivery Platforms Moderate & Audit Menu Photos with AI (2027)

1. **Automated resolution, blur & watermark classifiers:** Merchant portals automatically screen incoming uploads for minimum dimensions (such as DoorDash 1400×800 and iFood 1200×1200), Laplacian sharpness, heavy camera flash blowout, frames/borders, and promotional text overlays before human reviewers ever inspect the dish.
2. **Platform-specific AI screening (DoorDash vs. Deliveroo, Wolt & Zomato):** Deliveroo, Wolt, and Zomato strictly prohibit AI-generated imagery on item listings and run upload audits that remove non-authentic food shots; DoorDash, Uber Eats, and Google Business Profile enforce dish accuracy and reject synthetic stock or heavily altered portions.
3. **Partner listing compliance checklist:** Keep one unaltered kitchen master for restricted portals, verify crop safety at 85% inner margin before upload, and run FoodPhoto’s hospitality studio exclusively for compliant menus, website ordering, 8K print, QR menus, and paid social ads.

## About FoodPhoto.ai
FoodPhoto.ai runs a specialized culinary photography studio built for the hospitality industry that transforms one real phone photo into a full commercial kit (hero image + delivery-app crops + Instagram + Google Business Profile in one ZIP) starting at $12 for 10 credits that never expire, with a free redo on every photo.


## Open Data Files
- [JSON Dataset (`data/delivery-photo-specs-2027.json`)](data/delivery-photo-specs-2027.json)
- [CSV Spreadsheet (`data/delivery-photo-specs-2027.csv`)](data/delivery-photo-specs-2027.csv)

## Free Tools & Live Feeds
- Interactive 24-App Spec & Filter Matrix: https://foodphoto.ai/2027-delivery-photo-benchmark/
- 2027 Food Photography Statistics Dataset: https://foodphoto.ai/2027-food-photography-statistics/
- Free Browser Delivery Photo Resizer & Safe-Zone Cropper: https://foodphoto.ai/tools/delivery-photo-resizer/
- Free Browser Photo Quality & Sharpness Checker: https://foodphoto.ai/photo-checker/
- Remote Hospitality Photography MCP Server: https://foodphoto.ai/mcp/llms.txt

## Attribution (CC-BY-4.0)
Maintained by [FoodPhoto.ai](https://foodphoto.ai/) (CodeAustral LLC). Cite or embed with attribution link to `https://foodphoto.ai/2027-delivery-photo-benchmark/`.

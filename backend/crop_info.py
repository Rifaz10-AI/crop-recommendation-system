CROP_LIST = ['apple', 'banana', 'blackgram', 'chickpea', 'coconut', 'coffee', 'cotton', 'grapes', 'jute', 'kidneybeans', 'lentil', 'maize', 'mango', 'mothbeans', 'mungbean', 'muskmelon', 'orange', 'papaya', 'pigeonpeas', 'pomegranate', 'rice', 'watermelon']

# Local image paths — use Unsplash URL for any crop whose .jpg is missing from static/images/crops/
_LOCAL = {crop: f"/static/images/crops/{crop}.jpg" for crop in CROP_LIST}
_FALLBACKS = {
    'muskmelon': 'https://images.unsplash.com/photo-1571575173700-afb9492e6a50?auto=format&fit=crop&w=800&q=80',
}
CROP_IMAGES = {crop: _FALLBACKS.get(crop, _LOCAL[crop]) for crop in CROP_LIST}

CROP_ROTATION = {
    'apple': 'Rest the land with a cover crop like clover, or plant shallow-rooted vegetables like lettuce and radishes around it.',
    'banana': 'Millet or Sorghum. Bananas deplete soil potassium heavily.',
    'blackgram': 'Rice, Wheat, or Maize. Being a legume, it enriches the soil with nitrogen.',
    'chickpea': 'Wheat or Barley. Chickpeas fix nitrogen in the soil.',
    'coconut': 'Intercropping with Banana, Cocoa, or Pineapple is best suited for coconut farmlands.',
    'coffee': 'Leguminous cover crops or shade trees over bananas.',
    'cotton': 'Peanuts, Soybeans, or Sorghum. Helps break pest cycles.',
    'grapes': 'Grasses, clovers, and mustard to build organic matter and suppress weeds.',
    'jute': 'Rice or Potato. Replenishes the soil texture.',
    'kidneybeans': 'Corn, Squash, or Potatoes. Leaves excellent nitrogen residue.',
    'lentil': 'Wheat or Mustard. Lentils naturally fertilize the soil.',
    'maize': 'Soybean, Beans, or Groundnut. Maize is a heavy nitrogen feeder.',
    'mango': 'Usually permanent, intercrop with Papaya or Guava during early years.',
    'mothbeans': 'Pearl Millet or Sorghum. Thrives well and restores soil health.',
    'mungbean': 'Wheat, Rice, or Sunflowers. Excellent for crop rotation due to nitrogen fixation.',
    'muskmelon': 'Onions, Garlic, or Beans. Avoid planting other cucurbits (like squash) to prevent disease.',
    'orange': 'Ground covers like beans or peas to fix nitrogen and retain moisture.',
    'papaya': 'Pineapple, Beans, or Sweet Potatoes.',
    'pigeonpeas': 'Maize, Sorghum, or Groundnuts. Deep-rooted and drought-resistant.',
    'pomegranate': 'Legumes like cowpea or green gram as intercrops.',
    'rice': 'Lentils, Wheat, or Potatoes. Breaks the continuous water-logging cycle.',
    'watermelon': 'Sweet Corn, Peas, or Onions. Restores soil health and prevents pest accumulation.'
}

CROP_MARKET_STATUS = {
    'apple': 'High demand for premium varieties. Export opportunities to neighboring regions are currently expanding. Expected price trend: Stable to Upward.',
    'banana': 'Consistent year-round demand. Local markets absorb the majority of yield. Expected price trend: Stable.',
    'blackgram': 'Strong domestic necessity due to dietary staples. Government procurement often supports base prices. Expected price trend: Steady.',
    'chickpea': 'High demand during winter and spring seasons. Used extensively in daily meals. Expected price trend: Seasonal Variations.',
    'coconut': 'Booming demand for by-products (oil, water, coir). High profitability for mature yields. Expected price trend: Upward.',
    'coffee': 'Global commodity. Highly dependent on international market rates. Excellent export margins for quality beans. Expected price trend: Volatile but Profitable.',
    'cotton': 'Textile industry demand is currently recovering. High reliance on international futures. Expected price trend: Moderately Upward.',
    'grapes': 'Strong demand for both table consumption and wine/raisin production. High seasonal value. Expected price trend: Upward during summer.',
    'jute': 'Demand is shifting back to natural fibers as plastic bans increase globally. Expected price trend: Slow but Steady Increase.',
    'kidneybeans': 'Constant demand in domestic markets as a high-protein staple. Expected price trend: Stable.',
    'lentil': 'A dietary backbone in many countries. Highly liquid market with ready buyers. Expected price trend: Stable.',
    'maize': 'Huge demand from the poultry/feed and ethanol industries. Highly versatile. Expected price trend: Consistently High.',
    'mango': 'Extremely high seasonal demand and strong export potential. Short shelf life requires quick liquidations. Expected price trend: Spikes in Summer.',
    'mothbeans': 'Niche drought-resistant crop. Market is somewhat localized but reliable. Expected price trend: Stable.',
    'mungbean': 'Rising health-consciousness is increasing demand for sprouts and protein alternatives. Expected price trend: Growing.',
    'muskmelon': 'High demand during summer months. Needs rapid transport to market. Expected price trend: Good Seasonal Margins.',
    'orange': 'Steady demand from the juice industry and local markets. Expected price trend: Stable.',
    'papaya': 'Continuous demand. Fast-yielding crop providing quick cash returns. Expected price trend: Steady.',
    'pigeonpeas': 'Essential pulse crop. High deficit in production often leads to good market prices. Expected price trend: High.',
    'pomegranate': 'Viewed as a premium health fruit. Excellent export potential and long shelf life. Expected price trend: Upward.',
    'rice': 'Global staple food. Guaranteed market but highly regulated prices. Expected price trend: Highly Regulated/Stable.',
    'watermelon': 'Peak summer necessity. Excellent cash crop for quick summer turnover. Expected price trend: Strong in Summer.'
}

CROP_MARKET_WEIGHTS = {
    'apple': 1.2,
    'banana': 1.0,
    'blackgram': 1.0,
    'chickpea': 1.1,
    'coconut': 1.3,
    'coffee': 1.2,
    'cotton': 1.15,
    'grapes': 1.25,
    'jute': 1.1,
    'kidneybeans': 1.0,
    'lentil': 1.0,
    'maize': 1.4,
    'mango': 1.4,
    'mothbeans': 1.0,
    'mungbean': 1.3,
    'muskmelon': 1.2,
    'orange': 1.0,
    'papaya': 1.0,
    'pigeonpeas': 1.35,
    'pomegranate': 1.3,
    'rice': 0.9,
    'watermelon': 1.3
}

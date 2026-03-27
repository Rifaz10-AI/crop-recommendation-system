CROP_LIFECYCLE_PLAN = {
    'apple': {
        'pre_sowing': 'Deep ploughing is required. Basal dose: Apply well-rotted Farm Yard Manure (FYM) combined with {N}kg N, {P}kg P, and {K}kg K per hectare.',
        'sowing': 'Planting in pits (1m x 1m x 1m) spaced 5m apart. Best done in late winter before bud break.',
        'vegetative': 'Maintain consistent moisture. Based on {rainfall}mm rainfall, irrigate every 7-10 days in dry spells. Apply top dressing of Nitrogen to boost shoot growth.',
        'pest_management': 'Monitor for Apple Scab and Woolly Aphid. Use dormant sprays and sticky traps. Spray organic neem-based solutions immediately upon sighting.',
        'harvest': 'Harvest when skin color fully develops and fruit detaches easily without tearing the stem. Sort by grade for better market value.'
    },
    'banana': {
        'pre_sowing': 'Requires heavy tillage and leveling. Provide basal dressing with organic compost and your soil-specific {N}-{P}-{K} mix.',
        'sowing': 'Plant suckers in pits (60cm x 60cm). Space them at 1.8m x 1.8m. Planting usually starts at onset of monsoons.',
        'vegetative': 'Extremely water-intensive. Since current rainfall averages {rainfall}mm, ensure frequent irrigation. Apply top dressing fertilizers in splits.',
        'pest_management': 'Beware of Banana Weevil and Panama Wilt. Keep the orchard clean from dead leaves and maintain proper field drainage.',
        'harvest': 'Harvest when the bunch is fully mature, ridges on fruits become rounded, and leaves begin to dry. Ship while green.'
    },
    'blackgram': {
        'pre_sowing': 'Requires fine seedbed preparation. Incorporate a basal dose of {N}kg N and {P}kg P. As a legume, it needs less N.',
        'sowing': 'Seed spacing of 30cm x 10cm. Treat seeds with Rhizobium culture before sowing to boost nitrogen fixation.',
        'vegetative': 'Drought tolerant, but give light irrigation at flowering and pod filling stages depending on {rainfall}mm local rain.',
        'pest_management': 'Scout for Whitefly and Pod Borers. Use light traps or yellow sticky traps. Safe insecticides only when thresholds cross.',
        'harvest': 'Harvest when 70-80% pods turn black or brown. Uproot or cut plants strictly at base to retain soil nitrogen.'
    },
    'chickpea': {
        'pre_sowing': 'Rough seedbed is preferred for better aeration. Apply your baseline {N}-{P}-{K} as a basal application.',
        'sowing': 'Sow at 30cm x 10cm spacing. Optimal depth is 8-10cm so seeds utilize residual soil moisture.',
        'vegetative': 'Needs minimal water. Since your climate gets {rainfall}mm rainfall, only irrigate if pre-flowering stage is excessively dry.',
        'pest_management': 'Gram Pod Borer is a major threat. Spray Neem Seed Kernel Extract (NSKE) at early podding stage.',
        'harvest': 'Harvest when leaves turn reddish-brown and start shedding. Sun-dry for 5-6 days before threshing.'
    },
    'coconut': {
        'pre_sowing': 'Prepare pits of 1m x 1m x 1m. Fill with topsoil, organic manure, and {N}kg N, {K}kg K (Heavy K feeder).',
        'sowing': 'Plant seedlings leaving the top part of the nut visible. Space at least 7.5m apart to avoid canopy crossing.',
        'vegetative': 'With {rainfall}mm rain, supplemental drip irrigation is highly recommended for higher yields. Apply fertilizers in two splits (rainy season).',
        'pest_management': 'Watch out for Rhinoceros Beetle and Red Palm Weevil. Use pheromone traps to capture adult beetles safely.',
        'harvest': 'Harvest nuts 11-12 months after emergence of inflorescence for copra, or 7 months for tender coconut water.'
    },
    'coffee': {
        'pre_sowing': 'Clear land under partial shade trees. Neutralize pH {pH} if highly acidic. Add organic humus and targeted P & K.',
        'sowing': 'Plant seedlings 2-3 meters apart. Maintain temporary shade (like bananas or crotalaria) during initial years.',
        'vegetative': 'Coffee thrives with {rainfall}mm rain but requires a distinct dry period for uniform blossoming. Prune regularly for airflow.',
        'pest_management': 'White Stem Borer and Coffee Berry Borer are critical pests. Maintain shade balance and prune infested branches.',
        'harvest': 'Hand-pick only the fully ripe, red cherries. Processing (washing/drying) should happen within 12 hours of harvest.'
    },
    'cotton': {
        'pre_sowing': 'Deep ploughing is essential for its deep taproot. Apply 50% of your {N}kg N along with full {P}kg P and {K}kg K at sowing.',
        'sowing': 'Sow seeds 90cm x 60cm apart. Acid delinting of seeds helps rapid germination.',
        'vegetative': 'Requires adequate moisture during the growing phase but absolutely dry weather during boll bursting. Adjust based on {rainfall}mm.',
        'pest_management': 'Pink Bollworm and Whitefly are disastrous. Use pheromone traps, proper crop rotation, and Bt Cotton seeds if regional laws permit.',
        'harvest': 'Pick fully open bolls manually after morning dew dries up. Store in clean, dry places to avoid lint discoloration.'
    },
    'grapes': {
        'pre_sowing': 'Soil must have excellent drainage. Deep trenching required. Apply rich FYM and your base {P} and {K} levels.',
        'sowing': 'Plant rooted cuttings in spaced trenches. Immediately construct trellises (Bower system is highly effective).',
        'vegetative': 'Extremely sensitive to moisture. Regulate based on {rainfall}mm. Perform strict pruning in winter to force new fruiting shoots.',
        'pest_management': 'Downy Mildew and Thrips. Always maintain canopy airflow. Use targeted fungicides immediately post-rain.',
        'harvest': 'Harvest only when berries are fully sweet (no post-harvest ripening). Cut bunches with secateurs to prevent crushing.'
    },
    'jute': {
        'pre_sowing': 'Plough land to a fine tilth. Requires high organic matter. Add {N}kg N as basal dose.',
        'sowing': 'Broadcast seeds evenly (around 5-7 kg per hectare). Line sowing at 30cm spacing makes weeding easier.',
        'vegetative': 'Demands heavy water. The {rainfall}mm rain indicates if supplementary flooding is needed. Apply the rest of N after 30 days.',
        'pest_management': 'Jute Semilooper and Stem Weevil. Maintain field hygiene and use botanical pesticides in early stages.',
        'harvest': 'Harvest precisely at the small pod stage for best fiber quality. Ret the tied bundles in clean, stagnant water for 15-20 days.'
    },
    'kidneybeans': {
        'pre_sowing': 'Prepare a well-drained seedbed. Apply basal {P} and {K} to aid root development. pH {pH} is manageable.',
        'sowing': 'Sow at 40cm x 10cm. Do not plant too deep (3-4cm) as they are prone to rotting in cold/wet soils.',
        'vegetative': 'Frequent light irrigation is better than heavy flooding. Your {rainfall}mm rain should be monitored to prevent water-logging.',
        'pest_management': 'Bean Flies and Aphids. Seed treatment helps immensely. Avoid overhead irrigation to reduce fungal diseases.',
        'harvest': 'Pull plants when 80% pods turn yellow and dry. Dry in fields for a few days to reach 10% moisture content.'
    },
    'lentil': {
        'pre_sowing': 'Minimal tillage is required. Apply {N}-{P}-{K} as basal; being a legume it fixes its own nitrogen efficiently.',
        'sowing': 'Sow directly after the main rainy season. Line space 25cm. Excellent cover crop.',
        'vegetative': 'Very low water requirement. {rainfall}mm rain is typically plenty. One irrigation at pod formation maximizes yield.',
        'pest_management': 'Aphids and Pod Borers. Use yellow sticky traps early. Since they grow dense, weed early to prevent pest harboring.',
        'harvest': 'Harvest before fully dry to prevent pod shattering. Thresh after sun-drying the whole plant for a week.'
    },
    'maize': {
        'pre_sowing': 'Needs deep ploughing and breaking of clods. Maize is a heavy feeder: apply 1/3rd of your {N}kg N and full P & K as basal.',
        'sowing': 'Sow on ridges to avoid water-logging. Spacing of 60cm x 20cm. Use high-yielding hybrid seeds.',
        'vegetative': 'Crucial water needs at tasseling and silking stages. Adjust irrigation around your {rainfall}mm average. Top dress N twice.',
        'pest_management': 'Fall Armyworm and Stem Borer. Whorl application of sand + neem works well. Pheromone traps monitor moth flights.',
        'harvest': 'Harvest when husks dry and grain moisture is around 20%. Shelling can be done mechanically after further drying.'
    },
    'mango': {
        'pre_sowing': 'Dig 1m x 1m x 1m pits. Expose to sun for a month to kill pests. Fill with topsoil, FYM, and {P}-{K} fertilizers.',
        'sowing': 'Plant grafted saplings (spacing 10m x 10m). Provide staking immediately to protect from wind.',
        'vegetative': 'Irrigate young plants regularly. Mature trees only need water during fruit development. High {rainfall}mm is handled well if drained.',
        'pest_management': 'Mango Hoppers and Fruit Flies. Use pheromone traps for fruit flies and prune densely packed branches.',
        'harvest': 'Harvest mature green fruits leaving 1cm stem attached to avoid sap burn. Ripen artificially with safe ethylene gas if needed.'
    },
    'mothbeans': {
        'pre_sowing': 'Can thrive on rough seedbeds and poor soils. Provide a light dose of baseline {P} to boost establishment.',
        'sowing': 'Broadcast or line sow at 30cm spacing. Highly drought resistant.',
        'vegetative': 'Virtually no irrigation needed unless your {rainfall}mm is completely absent. It acts as an excellent living mulch.',
        'pest_management': 'Generally pest-resistant. Watch for Whiteflies in extremely dry spells.',
        'harvest': 'Harvest when pods mature. Often uprooted entirely and fed to livestock after extracting the seeds.'
    },
    'mungbean': {
        'pre_sowing': 'Plough 2-3 times for a fine tilth. Apply {P}kg P as basal dose. N is barely needed if seeds are inoculated with Rhizobium.',
        'sowing': 'Sow at 30cm x 10cm. Ideal as a catch crop between two major cereal seasons.',
        'vegetative': 'Needs irrigation at flowering and pod filling. Regulate based on the {rainfall}mm local conditions.',
        'pest_management': 'Yellow Mosaic Virus (spread by Whiteflies). Use virus-resistant varieties and control whitefly populations.',
        'harvest': 'Requires 2-3 pickings as pods mature unevenly. Pick black/brown pods promptly to avoid shattering.'
    },
    'muskmelon': {
        'pre_sowing': 'Soil must be light and sandy. Prepare raised beds. Incorporate generous FYM and base your fertilizing on {N}-{P}-{K}.',
        'sowing': 'Sow 2-3 seeds per hill on the side of raised beds. Space hills 60cm apart.',
        'vegetative': 'Maintain consistent moisture but stop watering completely one week before harvest to concentrate sugars. Watch {rainfall}mm levels.',
        'pest_management': 'Fruit flies and Powdery Mildew. Use fruit fly traps. Avoid wetting the foliage when watering.',
        'harvest': 'Harvest at the "full slip" stage (when the stem detaches from the fruit with a slight tug). Transport quickly.'
    },
    'orange': {
        'pre_sowing': 'Prepare pits 75cm x 75cm x 75cm. Fill with organic matter and required {N}-{P}-{K}. Soil pH {pH} should be managed if extreme.',
        'sowing': 'Plant budded saplings (spacing 6m x 6m) during early monsoons. Keep the bud union 15cm above ground.',
        'vegetative': 'Consistent watering during blooming/fruit set. With {rainfall}mm rain, ensure soils never remain water-logged.',
        'pest_management': 'Citrus Psylla and Leaf Miner. Regular pruning of water shoots and dormant oil sprays keep pests at bay.',
        'harvest': 'Fruits mature 8-9 months after flowering. Clip fruits using shears rather than pulling them off the branch.'
    },
    'papaya': {
        'pre_sowing': 'Extremely sensitive to water-logging. Prepare raised beds. Add {P} and {K} rich fertilizers.',
        'sowing': 'Plant seedlings at 1.8m x 1.8m. Plant 3 seedlings per pit, later keeping only one female/hermaphrodite tree per pit.',
        'vegetative': 'Heavy feeder. Apply splits of {N} and {K} every 2 months. Ring irrigation works best to keep water off the trunk.',
        'pest_management': 'Papaya Ring Spot Virus (PRSV - spread by Aphids). Eradicate infected plants immediately. Use reflective mulches.',
        'harvest': 'Harvest when fruits show a tint of yellow on the apical end. Sap flow stops when fully mature.'
    },
    'pigeonpeas': {
        'pre_sowing': 'Deep ploughing required. Apply your basal {P}kg P. Deep-rooted plant that thrives in varying pH {pH}.',
        'sowing': 'Spacing varies by variety (usually 60cm x 20cm). Excellent for intercropping with cereals.',
        'vegetative': 'Highly drought tolerant. If {rainfall}mm is low, one irrigation at flowering boosts yield by 30%.',
        'pest_management': 'Pod Borers are severe. Install bird perches in the field. Spray neem-based extract at 50% flowering.',
        'harvest': 'Harvest when 80% pods turn brown. Sun-dry for a few days before mechanical threshing.'
    },
    'pomegranate': {
        'pre_sowing': 'Thrives in dry climates. Dig 60cm pits and enrich with farmyard manure and {K}kg K for fruit quality.',
        'sowing': 'Plant rooted cuttings (spacing 5m x 5m). Better planted in early spring or late monsoon.',
        'vegetative': 'Prefers drip irrigation. Heavy rainfall ({rainfall}mm) causes fruit cracking; regulate watering during fruit maturation.',
        'pest_management': 'Fruit Borer (Anar Butterfly) is devastating. Bagging of fruits is the safest and most effective method.',
        'harvest': 'Harvest when the skin turns yellowish-red and taps make a metallic sound. Cut the fruit stalk cleanly.'
    },
    'rice': {
        'pre_sowing': 'Puddling (ploughing in standing water) is required to reduce percolation. Apply 50% {N} and full {P}, {K} as basal.',
        'sowing': 'Transplant 20-30 day old seedlings from nursery into main field. Plant 2-3 seedlings per hill.',
        'vegetative': 'Maintain continuous standing water (2-5cm). Local {rainfall}mm determines pump irrigation needs. Top dress N in two splits.',
        'pest_management': 'Stem Borer and Brown Plant Hopper. Drain water mid-season for a few days to disrupt hopper breeding.',
        'harvest': 'Harvest when 80% of panicles turn golden yellow. Drain the field completely 10-15 days before harvest.'
    },
    'watermelon': {
        'pre_sowing': 'Plough land to a fine tilth. Prepare raised beds. Need high {N} and {K} for vine and fruit growth.',
        'sowing': 'Sow 2-3 seeds per pit spacing 1.5m apart. Treat seeds to prevent soil-borne fungi.',
        'vegetative': 'Frequent watering is needed but stop watering 5 days before harvest to keep fruits sweet. Track {rainfall}mm to avoid over-watering.',
        'pest_management': 'Cucumber Beetles and Fruit Fly. Use pheromone traps and crop rotation to break pest cycles.',
        'harvest': 'Harvest when the tendril nearest the fruit dries up, and the fruit gives a dull/muffled sound when thumped.'
    }
}

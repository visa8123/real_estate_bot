
PROPERTIES = [
    {
        "id": 1,
        "name": "Green Valley Apartments",
        "location": "Velachery",
        "bhk": 2,
        "price": 6500000,
        "area": 1050,
        "amenities": ["Parking", "Lift", "Security"],
        "description": "A comfortable apartment with essential amenities."
    },
    {
        "id": 2,
        "name": "Sunrise Residency",
        "location": "Tambaram",
        "bhk": 3,
        "price": 8500000,
        "area": 1400,
        "amenities": ["Parking", "Gym", "Security"],
        "description": "Spacious family apartment."
    },
    {
        "id": 3,
        "name": "Ocean View Homes",
        "location": "ECR",
        "bhk": 2,
        "price": 7500000,
        "area": 1150,
        "amenities": ["Swimming Pool", "Gym", "Parking"],
        "description": "Modern apartment with lifestyle amenities."
    },
    {
        "id": 4,
        "name": "Royal Garden Villas",
        "location": "OMR",
        "bhk": 3,
        "price": 12000000,
        "area": 1800,
        "amenities": ["Garden", "Parking", "Security"],
        "description": "Spacious villa-style residential property."
    },
    {
        "id": 5,
        "name": "Metro Heights",
        "location": "Anna Nagar",
        "bhk": 2,
        "price": 9000000,
        "area": 1250,
        "amenities": ["Lift", "Gym", "Parking"],
        "description": "Contemporary apartment in Anna Nagar."
    },
    {
        "id": 6,
        "name": "Elite Square",
        "location": "Porur",
        "bhk": 3,
        "price": 7800000,
        "area": 1450,
        "amenities": ["Parking", "Security", "Children's Play Area"],
        "description": "Family-friendly apartment with recreational facilities."
    },
    {
        "id": 7,
        "name": "Lakeview Residency",
        "location": "Medavakkam",
        "bhk": 2,
        "price": 5800000,
        "area": 1000,
        "amenities": ["Parking", "Lift", "Garden"],
        "description": "Affordable apartment with essential amenities."
    },
    {
        "id": 8,
        "name": "Urban Nest",
        "location": "Sholinganallur",
        "bhk": 3,
        "price": 9500000,
        "area": 1550,
        "amenities": ["Gym", "Swimming Pool", "Parking"],
        "description": "Modern residential apartment."
    }
]


def format_price(price):
    if price >= 10000000:
        return f"₹{price / 10000000:.2f} Cr"
    return f"₹{price / 100000:.0f} Lakhs"


def get_property_context():
    details = []

    for p in PROPERTIES:
        details.append(
            f"""
            Property: {p['name']}
            Location: {p['location']}
            Bedrooms: {p['bhk']} BHK
            Price: {format_price(p['price'])}
            Area: {p['area']} sq.ft
            Amenities: {', '.join(p['amenities'])}
            Description: {p['description']}
            """
        )

    return "\n".join(details)

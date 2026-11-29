def match_outfit(
    color,
    occasion
):


    outfits={


    "black":
    {
        "casual":
        [
        "White Shirt",
        "Blue Jeans"
        ],

        "party":
        [
        "Black Blazer",
        "Formal Shoes"
        ]
    },


    "blue":
    {
        "casual":
        [
        "White Tshirt",
        "Sneakers"
        ]
    }


    }


    return outfits.get(
        color,
        {}
    ).get(
        occasion,
        []
    )
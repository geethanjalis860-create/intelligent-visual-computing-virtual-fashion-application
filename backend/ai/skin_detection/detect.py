import math


# =========================================================
# SKIN COLOR REFERENCE PALETTE
# =========================================================

SKIN_COLORS = [

    {
        "name": "Porcelain",
        "hex": "#FFF5F1",
        "rgb": (255, 245, 241)
    },

    {
        "name": "Ivory",
        "hex": "#FDF0ED",
        "rgb": (253, 240, 237)
    },

    {
        "name": "Fair",
        "hex": "#F9E4D4",
        "rgb": (249, 228, 212)
    },

    {
        "name": "Peach",
        "hex": "#F7E2D3",
        "rgb": (247, 226, 211)
    },

    {
        "name": "Bisque",
        "hex": "#F3D7C6",
        "rgb": (243, 215, 198)
    },

    {
        "name": "Beige",
        "hex": "#EAD2C1",
        "rgb": (234, 210, 193)
    },

    {
        "name": "Sand",
        "hex": "#E3C2B0",
        "rgb": (227, 194, 176)
    },

    {
        "name": "Honey",
        "hex": "#D7A781",
        "rgb": (215, 167, 129)
    },

    {
        "name": "Olive",
        "hex": "#C99D7A",
        "rgb": (201, 157, 122)
    },

    {
        "name": "Golden",
        "hex": "#C18C5D",
        "rgb": (193, 140, 93)
    },

    {
        "name": "Bronze",
        "hex": "#A0704E",
        "rgb": (160, 112, 78)
    },

    {
        "name": "Caramel",
        "hex": "#8D5B3A",
        "rgb": (141, 91, 58)
    },

    {
        "name": "Chestnut",
        "hex": "#6F4229",
        "rgb": (111, 66, 41)
    },

    {
        "name": "Espresso",
        "hex": "#4B3022",
        "rgb": (75, 48, 34)
    },

    {
        "name": "Ebony",
        "hex": "#311F18",
        "rgb": (49, 31, 24)
    }

]


# =========================================================
# FASHION COLOR RECOMMENDATIONS
# =========================================================

FASHION_COLORS = {

    "Porcelain": [
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        },
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Black",
            "hex": "#000000"
        }
    ],

    "Ivory": [
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Maroon",
            "hex": "#800000"
        },
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Plum",
            "hex": "#8E4585"
        },
        {
            "name": "Black",
            "hex": "#000000"
        }
    ],

    "Fair": [
        {
            "name": "Rose Pink",
            "hex": "#FF66A3"
        },
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Wine",
            "hex": "#722F37"
        },
        {
            "name": "Teal",
            "hex": "#008080"
        },
        {
            "name": "Black",
            "hex": "#000000"
        }
    ],

    "Peach": [
        {
            "name": "Coral",
            "hex": "#FF7F50"
        },
        {
            "name": "Teal",
            "hex": "#008080"
        },
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Olive Green",
            "hex": "#808000"
        },
        {
            "name": "Maroon",
            "hex": "#800000"
        }
    ],

    "Bisque": [
        {
            "name": "Teal",
            "hex": "#008080"
        },
        {
            "name": "Forest Green",
            "hex": "#228B22"
        },
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        },
        {
            "name": "Mustard",
            "hex": "#FFDB58"
        }
    ],

    "Beige": [
        {
            "name": "Olive Green",
            "hex": "#808000"
        },
        {
            "name": "Rust",
            "hex": "#B7410E"
        },
        {
            "name": "Teal",
            "hex": "#008080"
        },
        {
            "name": "Navy Blue",
            "hex": "#000080"
        },
        {
            "name": "Wine",
            "hex": "#722F37"
        }
    ],

    "Sand": [
        {
            "name": "Forest Green",
            "hex": "#228B22"
        },
        {
            "name": "Teal",
            "hex": "#008080"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        },
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Mustard",
            "hex": "#FFDB58"
        }
    ],

    "Honey": [
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Deep Purple",
            "hex": "#4B0082"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        },
        {
            "name": "Cream",
            "hex": "#FFFDD0"
        }
    ],

    "Olive": [
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Coral",
            "hex": "#FF7F50"
        },
        {
            "name": "Plum",
            "hex": "#8E4585"
        },
        {
            "name": "Cream",
            "hex": "#FFFDD0"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        }
    ],

    "Golden": [
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Purple",
            "hex": "#800080"
        },
        {
            "name": "Burgundy",
            "hex": "#800020"
        },
        {
            "name": "White",
            "hex": "#FFFFFF"
        }
    ],

    "Bronze": [
        {
            "name": "Turquoise",
            "hex": "#40E0D0"
        },
        {
            "name": "Cobalt Blue",
            "hex": "#0047AB"
        },
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Cream",
            "hex": "#FFFDD0"
        },
        {
            "name": "Coral",
            "hex": "#FF7F50"
        }
    ],

    "Caramel": [
        {
            "name": "Turquoise",
            "hex": "#40E0D0"
        },
        {
            "name": "Royal Blue",
            "hex": "#4169E1"
        },
        {
            "name": "Mustard",
            "hex": "#FFDB58"
        },
        {
            "name": "Coral",
            "hex": "#FF7F50"
        },
        {
            "name": "Cream",
            "hex": "#FFFDD0"
        }
    ],

    "Chestnut": [
        {
            "name": "Sky Blue",
            "hex": "#87CEEB"
        },
        {
            "name": "Mint Green",
            "hex": "#98FF98"
        },
        {
            "name": "Lavender",
            "hex": "#E6E6FA"
        },
        {
            "name": "Mustard",
            "hex": "#FFDB58"
        },
        {
            "name": "Cream",
            "hex": "#FFFDD0"
        }
    ],

    "Espresso": [
        {
            "name": "Turquoise",
            "hex": "#40E0D0"
        },
        {
            "name": "Coral",
            "hex": "#FF7F50"
        },
        {
            "name": "Gold",
            "hex": "#FFD700"
        },
        {
            "name": "Mint Green",
            "hex": "#98FF98"
        },
        {
            "name": "Lavender",
            "hex": "#E6E6FA"
        }
    ],

    "Ebony": [
        {
            "name": "White",
            "hex": "#FFFFFF"
        },
        {
            "name": "Cobalt Blue",
            "hex": "#0047AB"
        },
        {
            "name": "Emerald Green",
            "hex": "#50C878"
        },
        {
            "name": "Gold",
            "hex": "#FFD700"
        },
        {
            "name": "Hot Pink",
            "hex": "#FF69B4"
        }
    ]

}


# =========================================================
# RGB COLOR DISTANCE
# =========================================================

def color_distance(rgb1, rgb2):

    r1, g1, b1 = rgb1
    r2, g2, b2 = rgb2

    return math.sqrt(
        (r1 - r2) ** 2 +
        (g1 - g2) ** 2 +
        (b1 - b2) ** 2
    )


# =========================================================
# DETECT CLOSEST SKIN COLOR
# =========================================================

def detect_skin_color(rgb):

    # Make sure values are valid
    r = max(
        0,
        min(255, int(rgb[0]))
    )

    g = max(
        0,
        min(255, int(rgb[1]))
    )

    b = max(
        0,
        min(255, int(rgb[2]))
    )

    input_rgb = (
        r,
        g,
        b
    )


    # -----------------------------------------------------
    # FIND CLOSEST REFERENCE COLOR
    # -----------------------------------------------------

    closest_color = None

    smallest_distance = float("inf")


    for color in SKIN_COLORS:

        distance = color_distance(
            input_rgb,
            color["rgb"]
        )

        if distance < smallest_distance:

            smallest_distance = distance

            closest_color = color


    # -----------------------------------------------------
    # FASHION RECOMMENDATIONS
    # -----------------------------------------------------

    recommended_colors = FASHION_COLORS.get(
        closest_color["name"],
        []
    )


    # -----------------------------------------------------
    # RETURN RESULT
    # -----------------------------------------------------

    return {

        "skin_color": {

            "name":
                closest_color["name"],

            "hex":
                closest_color["hex"],

            "rgb": {

                "r":
                    closest_color["rgb"][0],

                "g":
                    closest_color["rgb"][1],

                "b":
                    closest_color["rgb"][2]

            }

        },

        "recommended_colors":
            recommended_colors

    }


# =========================================================
# BACKWARD COMPATIBILITY
# =========================================================

def detect_skin_tone(rgb):

    result = detect_skin_color(rgb)

    return result[
        "skin_color"
    ]["name"]
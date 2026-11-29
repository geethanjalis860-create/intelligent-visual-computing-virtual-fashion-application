def analyze_wardrobe(products):


    suggestions=[]


    for item in products:


        if item["color"]=="black":

            suggestions.append(
                "Match with blue jeans"
            )


        if item["occasion"]=="formal":

            suggestions.append(
                "Add blazer"
            )


    return suggestions
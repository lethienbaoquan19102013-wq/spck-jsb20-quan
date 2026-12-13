products = [

    {
        'name': "TABLE",
        'description': "A simple table suitable for everyday use.",
        'price': "$10",
        'material': "Wood",
        'color': "Light brown",
        'image': "../images/table.png"
    },

    {
        'name': "SHELF",
        'description': "A practical shelf for storing books and decorations.",
        'price': "$10",
        'material': "Wood",
        'color': "Light brown",
        'image': "../images/shelf.png"
    },

    {
        'name': "WOODEN CHAIR",
        'description': "A simple and comfortable wooden chair for everyday use.",
        'price': "$15",
        'material': "Solid wood",
        'color': "Natural brown",
        'image': "../images/wooden-chair.png"
    },

    {
        'name': "DINING TABLE",
        'description': "A classic dining table with enough space for the whole family.",
        'price': "$40",
        'material': "Wood",
        'color': "Light brown",
        'image': "../images/dining-table.png"
    },

    {
        'name': "BOOKCASE",
        'description': "A practical bookcase for storing books and decorations.",
        'price': "$30",
        'material': "Wood",
        'color': "Dark brown",
        'image': "../images/bookcase.png"
    },

    {
        'name': "SOFA",
        'description': "A comfortable sofa designed for relaxing and spending time with family.",
        'price': "$60",
        'material': "Fabric and wood",
        'color': "Beige",
        'image': "../images/sofa.png"
    },

    {
        'name': "SIDEBOARD",
        'description': "A stylish sideboard with useful storage space for your home.",
        'price': "$45",
        'material': "Wood",
        'color': "Brown",
        'image': "../images/sideboard.png"
    },

    {
        'name': "FLOOR LAMP",
        'description': "A simple floor lamp that provides warm and pleasant lighting.",
        'price': "$20",
        'material': "Metal and fabric",
        'color': "Black and cream",
        'image': "../images/floor-lamp.png"
    },

    {
        'name': "WOODEN CABINET",
        'description': "A compact wooden cabinet for storing household items and accessories.",
        'price': "$35",
        'material': "Wood",
        'color': "Dark brown",
        'image': "../images/wooden-cabinet.png"
    },

    {
        'name': "CHAIR",
        'description': "A simple and comfortable wooden chair designed for everyday use.",
        'price': "$15",
        'material': "Solid wood",
        'color': "Natural brown",
        'image': "../images/chair.png"
    },

    {
        'name': "DESK",
        'description': "A sturdy wooden desk with plenty of space for studying and working.",
        'price': "$35",
        'material': "Wood",
        'color': "Light brown",
        'image': "../images/desk.png"
    }

]

for i in range(len(products)):
    for product in products:
        html = f"""
            <!DOCTYPE html>
            <html lang="en">

            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">

                <title>{product["name"].title()} - Furniture</title>
                <link rel="icon" type="image/png" href="../images/icon.png">

                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                    rel="stylesheet">

                <link rel="stylesheet" href="../style.css">
            </head>

            <body class="body">

                <nav class="navbar sticky-top">
                    <a href="../login.html" class="nav-link login-link">Login</a>
                    <div class="container-fluid d-flex justify-content-center gap-5">

                        <a href="../home.html" class="nav-link">Home</a>
                        <a href="../shop.html" class="nav-link">Products</a>
                        <a href="../about.html" class="nav-link">About Us</a>
                        <a href="../feedback.html" class="nav-link">Feedbacks</a>
                        <a href="../home.html#contact" class="nav-link">Contact</a>

                    </div>
                </nav>

                <h1 class="text-center title">
                    {product["name"]}
                </h1>

                <div class="box">

                    <div class="product-detail">

                        <img src="{product["image"]}" alt="{product["name"]}">

                        <div class="text-box">

                            <p>
                                {product["description"]}
                            </p>

                            <p>
                                Price: {product["price"]}
                            </p>

                            <p>
                                Material: {product["material"]}
                            </p>

                            <p>
                                Color: {product["color"]}
                            </p>

                        </div>

                    </div>

                    <div class="product-detail-1">

                        <button class="add-button" onclick="alert('Added to cart!')">
                            Add to Cart
                        </button>

                        <button class="add-button" onclick="alert('Thank you for your order!')">
                            Buy Now
                        </button>

                    </div>

                </div>

                <form action="../shop.html"><button class="back-button">&larr; Back to shop</button></form>

            

                <footer>
                    <div class="d-flex text-center justify-content-center gap-3">
                        <p>@ 2026 Furniture</p>
                        <p>•</p>
                        <p>Made by The Company</p>
                    </div>
                </footer>

            </body>

            </html>
            """
        with open(f"products/{product['name'].lower()}.html", "w", encoding="utf-8") as file:
            file.write(html)
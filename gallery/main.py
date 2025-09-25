html = """
    <html>
        <head>
            <title></title>
        </head>
        <body>
            <h1>My Gallery</h1>
                <img src="image/pizza.jpg">
        </body>
    </html>

"""

print(html)

# Write HTML String toi file.html
with open("index.html", "w") as file:
    file.write(html)
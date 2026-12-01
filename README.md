A QR Code Generator using Flask is a lightweight Python web application that converts user-provided text, URLs, or other data into scannable Quick Response (QR) code images.
It combines Flask (a micro web framework) to handle web requests and user interfaces, with Python’s qrcode and Pillow libraries to generate and format the actual images.

How It Works

• User Input. The user visits a web page rendered by Flask and enters a link or text into an HTML form.
• Request Handling. Submitting the form sends a POST or GET request containing the input data to a Flask route.
• QR Generation. The server passes the data to the qrcode library, which encodes the text into a matrix and renders it as an image (typically a PNG).
• In-Memory Processing. Rather than cluttering the server's hard drive with temporary files, the app typically saves the generated image into an in-memory byte buffer (io.BytesIO).
• Display or Download. Flask sends the image back to the browser using send_file(), either displaying it directly on the page or prompting an immediate download.

Common Features & Extensions

• Custom Styling. Adjusting QR code colors (fill_color and back_color), box sizes, borders, and error-correction levels.
• QR Decoding. Adding a file-upload feature (using tools like OpenCV or pyzbar) so users can upload existing QR images to read their hidden data.
• REST API Mode. Exposing a direct endpoint (e.g., /qr?url=...) that returns raw QR images for other apps to consume on the fly.

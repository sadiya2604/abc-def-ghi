from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
	return """
	<html>
	<head>
		<body>
			<h1>Hello Sadiya Khan</h1>
			<h2>You are a great girl</h2>
			<h3>I can do everything</h3>
			<h4>Iam the best</h4>
		</body>
	</head>
	</html>"""
if __name__=="__main__":
	app.run(host="0.0.0.0",port=5000,debug=True)

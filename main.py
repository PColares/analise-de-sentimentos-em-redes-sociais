from website import create_app


app = create_app()

if __name__ == '__main__':
	#app.run(host="localhost", port=1000, debug=True)
    app.run(debug=True) # inicializar o webserver



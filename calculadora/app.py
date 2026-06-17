import web

urls = (
    '/', 'controllers.index.Index',
    '/imc', 'controllers.imc.Imc'
)

app = web.application(urls, globals())

if __name__ == "__main__":
    app.run()

import web
render = web.template.render('views')
class Imc:
    def GET(self):
        return render.render.Imc()
    
    def ROOM(self):
        peso = float()
        altura = float()
        resultado = peso / (altura**2)

        analisis = (
            if (resultado < 18.5)
                return "bajo peso"
            elif(resultado > 18.5 and resultado < 24.9)
                return "normal"
            elif(resultado > 24.9 and resultado < 29.9)
                return "sobrepeso"
            elif(resultado > 30)
                if(resultado < 35)
                    return "Obesidad grado I"
                if(resultado < 40)
                    return "Obesidad grado II"
                if(resultado > 40)
                    return "Obesidad grado III"
        )
        return resultado
        #if operation =     


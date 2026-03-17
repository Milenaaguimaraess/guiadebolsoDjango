from django.shortcuts import render

# Create your views here.
# essa prox parte a seguir em antes do index e etc
def index(request):
    # um dicionario tem uma chave e valor
    dados = {
        1:{
            "nome":"Joaquim",
            "Entidade":"Senai"
        },
        2:{
            "nome":"Milena",
            "Entidade":"Brasal"
        },
        3:{
            "nome":"Erick",
            "Entidade":"Café Export"
        }
    }
    # após as coisas de cima, tem mais coisa pra colocar 
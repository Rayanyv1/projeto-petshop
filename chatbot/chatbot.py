from datetime import datetime


def chatbot ():
    print("ChatBot: Oi! Seja bem-vindo(a) ao teste de cadastro. Me chamo Samuk. Qual é o seu nome?")
    while True:
        nome_do_usuario = input("Usuario: ")
        if nome_do_usuario.strip():
            print(f"ChatBot: Olá {nome_do_usuario}, Agora preciso da sua data de nascimento... ")
            print("ChatBot: Por favor, use o formato DD/MM/AAAA (ex: 15/05/1990).")
            break
        else:
            print("ChatBot: Poxa não entendi, mas vamos tentar novamente!")

    while True:
        data_de_nascimento = input("Usuario: ")
        data_formatada = data_de_nascimento.strip()

        try:
            data_objeto = datetime.strptime( data_formatada, '%d/%m/%Y')
            print("ChatBot: Ótimo! Seus dados foram cadastrados com sucesso.")
            print(f"ChatBot: Só para confirmar, Nome:{nome_do_usuario} Data de nascimento: {data_objeto.strftime('%d/%m/%Y')}")
            print("ChatBot: Obrigado por participar!")
            break  

        except ValueError:
        
            if not data_formatada:
                 print("ChatBot: Por favor, digite sua data de nascimento.")
            else:
                print("ChatBot: Poxa, o formato da data está incorreto. Por favor, use APENAS números e barras, como no exemplo: DD/MM/AAAA (ex: 15/05/1990).")
chatbot()
import os

restaurantList = [
   {
      "id": "1",
      "name": "Café com Prosa",
   },
   {
      "id": "2",
      "name": "Churras do Gordo",
   },
]

def show_restaurant_name():
  print('''
      █▀ ▄▀█ █▄▄ █▀█ █▀█   █▀▀ ▀▄▀ █▀█ █▀█ █▀▀ █▀ █▀
      ▄█ █▀█ █▄█ █▄█ █▀▄   ██▄ █░█ █▀▀ █▀▄ ██▄ ▄█ ▄█
        ''')

def show_options():
  print('1. Cadastrar restaurante')
  print('2. Lista restaurantes')
  print('3. Ativar restaurante')
  print('4. Sair\n')

def ask_options():
  try:
    chosen_option = int(input('Escolha uma opção: '))
    # print(f'Você escolheu a opção: {chosen_option}.')
    if chosen_option == 1:
        signning_restaurant()
    elif chosen_option == 2:
        listing_restaurant()
    elif chosen_option == 3:
        activating_restaurant()
    elif chosen_option == 4:
        shutting_app()
    else:
        invalid_option()
  except:
     invalid_option()

def invalid_option():
   print('Opção invalida')
   input('Informe qualquer tecla para voltar: ')
   main()

def signning_restaurant():
    os.system('cls');
    print('Cadastro de novos restaurantes\n')
    restaurant_name = input('Informe o nome do restaurante que deseja cadastrar: ')
    restaurantList.append(restaurant_name)
    print(f'\nRestaurante {restaurant_name} cadastrado com sucesso')
    input('\nDigite uma tecla para voltar ao menu principal.')
    main()

def listing_restaurant():
    print('Listando...')

def activating_restaurant():
    print('Ativando...')

def shutting_app():
    os.system('cls')
    print('Encerrando o app...')

def main():
    os.system('cls')
    show_restaurant_name()
    show_options()
    ask_options()

if __name__ == '__main__':
   main()

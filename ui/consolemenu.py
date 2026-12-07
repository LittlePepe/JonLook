from art import tprint
import os
import time

class ConsoleMenu:

    def __init__(self, credential_manager):
        self.credential = credential_manager

    @staticmethod
    def clear_screen():
        os.system("cls" if os.name == "nt" else "clear")


    def display_menu(self):

        self.clear_screen()
        self.display_banner()

        print("1. Consult")
        print("2. Register a new credential")
        print("3. Change the master key")
        print("4. Exit")

    def get_option(self):
        return input("Select an option: ")

    def option_menu(self):

        while True:
            self.display_menu()
            option = self.get_option()

            if not self.execute_option(option):
                break

        

    def execute_option(self, option: str):

        self.clear_screen()
        self.display_banner()

        if option == "1":
            return self.get_credential_display()

        elif option == "2":
            return self.add_credential()
             

        elif option == "3":
            print("Changing master key")

        elif option == "4":
            print("Exiting")
            return False

        else:
            print("Invalid option!")

        return True

    # Busca por credencial pelo ID e exibe as informações

    # def get_credential(self):
    #     get_id = int(input("Set ID: "))
    #     credential = self.credential.get_credential(get_id)
    # 
    #    if credential is None:
    #        print("Credential not found")
    #        return True
    #    
    #    print(f'| ID: {credential.id}\n| Platform: {credential.plataform}\n| Login: {credential.login}\n| Password: {credential.password}\n| Link: {credential.link}')
    #    
    #    while True:
    #        set_back = input("Press e to back: ").lower()
    #
    #       if set_back == "e":
    #           return True
    #
    #       print("Invalide set")

    def get_credential_display(self):
        plataforms_list = self.credential.get_options_platform()
        print("Available platforms:")

        for index, plataform in enumerate(plataforms_list, start=1):
            print(f"{index}. {plataform}")
        platform_option = input("Select a platform: ")
        if platform_option.isdigit() and 1 <= int(platform_option) <= len(plataforms_list):
            selected_platform = plataforms_list[int(platform_option) - 1]
            credential = self.credential.get_credential(selected_platform)

        self.clear_screen()
        self.display_banner()

        print(self.credential.display_credentials(credential))

        while True:
            set_back = input("Press e to back: ").lower()

            if set_back == "e":
                return True

            print("Invalid set")

    def add_credential(self):
        
        # Testar gravação de uma credencial
        plataform_input = input("Platform: ")
        login_input = input("Login: ")
        password_input = input("Password: ")
        link_input = input("Url Link (optional): ")

        self.credential.add_credential(link_input, password_input, plataform_input, login_input)

        print('\n Credential added successfully')
        time.sleep(1.5)
        
        return True

    @staticmethod
    def display_banner():
        tprint("Jon Look", font="small")
        print("============== JonLook ==============")


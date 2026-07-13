import uuid


class Cliente:
    """dados do hospede"""
    def __init__(self, nome, telefone, email):
        self.id = str(uuid.uuid4())[:6]  
        self.nome = nome
        self.telefone = telefone
        self.email = email


class Quarto:
    """identificador do quarto"""
    def __init__(self, numero, tipo, preco):
        self.numero = numero
        self.tipo = tipo          
        self.preco = preco        
        self.disponivel = True    


class Reserva:
    """configuração da reserva"""
    def __init__(self, cliente, quarto, checkin, checkout):
        self.id = str(uuid.uuid4())[:6]
        self.cliente = cliente
        self.quarto = quarto
        self.checkin = checkin
        self.checkout = checkout
        self.status = "Ativa"     


class GerenciadorDeReservas:
    def __init__(self):
        self.clientes = []
        self.quartos = []
        self.reservas = []

    def quartos_disponiveis(self):
        return [q for q in self.quartos if q.disponivel]

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def editar_cliente(self, cliente, nome, telefone, email):
        """troca os dadinhos de um cliente que já existe"""
        cliente.nome = nome
        cliente.telefone = telefone
        cliente.email = email

    def criar_reserva(self, cliente, quarto, checkin, checkout):
        if not quarto.disponivel:
            return None  
        nova = Reserva(cliente, quarto, checkin, checkout)
        quarto.disponivel = False
        self.reservas.append(nova)
        return nova

    def cancelar_reserva(self, reserva):
        reserva.status = "Cancelada"
        reserva.quarto.disponivel = True  

    def modificar_reserva(self, reserva, novo_cliente, novo_quarto, novo_checkin, novo_checkout):
        """muda o cliente, o quarto ou as datas de uma reserva que já existe"""
        # se o quarto for trocado, precisa liberar o antigo e ocupar o novo
        if novo_quarto is not reserva.quarto:
            if not novo_quarto.disponivel:
                return False  # ixi, o quarto novo já tá ocupado
            reserva.quarto.disponivel = True
            novo_quarto.disponivel = False
            reserva.quarto = novo_quarto

        reserva.cliente = novo_cliente
        reserva.checkin = novo_checkin
        reserva.checkout = novo_checkout
        return True

    def listar_reservas(self):
        return self.reservas

    def listar_clientes(self):
        return self.clientes
    

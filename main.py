import flet as ft

from classes import (
    Cliente,
    Quarto,
    Reserva,
    GerenciadorDeReservas,
)

def main(page: ft.Page):
    page.title = "Refúgio dos Sonhos 🏨"
    page.padding = 20
    page.scroll = "auto"

    gerente = GerenciadorDeReservas()

    gerente.quartos.append(Quarto(101, "single", 150))
    gerente.quartos.append(Quarto(102, "double", 220))
    gerente.quartos.append(Quarto(103, "suite", 400))
    gerente.quartos.append(Quarto(104, "single", 150))

    lista_quartos_col = ft.Column()

    def desenhar_quartos():
        lista_quartos_col.controls.clear()
        for q in gerente.quartos:
            if q.disponivel:
                cor = "green"
                status_txt = "Disponível ✅"
            else:
                cor = "red"
                status_txt = "Ocupado ❌"

            linha = ft.Container(
                content=ft.Row(
                    [
                        ft.Text(f"Quarto {q.numero} - {q.tipo} - R$ {q.preco:.2f}/diária"),
                        ft.Text(status_txt, color=cor, weight="bold"),
                    ],
                    alignment="spaceBetween",
                ),
                padding=10,
                border=ft.Border.all(1, "grey400"),
                border_radius=10,
                margin=ft.Margin.only(bottom=6),
            )
            lista_quartos_col.controls.append(linha)
        page.update()

    tela_inicial = ft.Column(
        [
            ft.Text("Quartos do hotel 🛏️", size=20, weight="bold"),
            lista_quartos_col,
            ft.Button("🔄 Atualizar lista", on_click=lambda e: desenhar_quartos()),
        ]
    )

    campo_nome = ft.TextField(label="Nome")
    campo_telefone = ft.TextField(label="Telefone")
    campo_email = ft.TextField(label="E-mail")
    aviso_cliente = ft.Text("")
    lista_clientes_col = ft.Column()

    cliente_em_edicao = {"atual": None}

    def editar_cliente_click(cliente):
        cliente_em_edicao["atual"] = cliente
        campo_nome.value = cliente.nome
        campo_telefone.value = cliente.telefone
        campo_email.value = cliente.email
        btn_salvar_cliente.content = "💾 Salvar edição"
        aviso_cliente.value = f"Editando {cliente.nome}..."
        aviso_cliente.color = "blue"
        page.update()

    def cancelar_edicao_cliente_click(e):
        cliente_em_edicao["atual"] = None
        campo_nome.value = ""
        campo_telefone.value = ""
        campo_email.value = ""
        btn_salvar_cliente.content = "➕ Adicionar cliente"
        aviso_cliente.value = ""
        page.update()

    def desenhar_clientes():
        lista_clientes_col.controls.clear()
        for c in gerente.listar_clientes():
            lista_clientes_col.controls.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Text(f"👤 {c.nome} | 📞 {c.telefone} | ✉️ {c.email} | id: {c.id}"),
                            ft.Button("✏️ Editar", on_click=lambda e, cli=c: editar_cliente_click(cli)),
                        ],
                        alignment="spaceBetween",
                    ),
                    padding=8,
                    border=ft.Border.all(1, "grey300"),
                    border_radius=8,
                    margin=ft.Margin.only(bottom=4),
                )
            )
        page.update()

    def adicionar_cliente_click(e):
        if campo_nome.value == "" or campo_telefone.value == "" or campo_email.value == "":
            aviso_cliente.value = "Erro, preencha novamente"
            aviso_cliente.color = "red"
            page.update()
            return

        if cliente_em_edicao["atual"] is not None:
            gerente.editar_cliente(
                cliente_em_edicao["atual"], campo_nome.value, campo_telefone.value, campo_email.value
            )
            aviso_cliente.value = "Cliente editado! ✏️"
            aviso_cliente.color = "green"
            cliente_em_edicao["atual"] = None
            btn_salvar_cliente.content = "➕ Adicionar cliente"
        else:
            novo = Cliente(campo_nome.value, campo_telefone.value, campo_email.value)
            gerente.adicionar_cliente(novo)
            aviso_cliente.value = "Cliente adicionado! 🎉"
            aviso_cliente.color = "green"

        campo_nome.value = ""
        campo_telefone.value = ""
        campo_email.value = ""

        desenhar_clientes()
        atualizar_dropdown_clientes()  

    btn_salvar_cliente = ft.Button("➕ Adicionar cliente", on_click=adicionar_cliente_click)

    tela_clientes = ft.Column(
        [
            ft.Text("Clientes 👩‍💼", size=20, weight="bold"),
            campo_nome,
            campo_telefone,
            campo_email,
            ft.Row([btn_salvar_cliente, ft.Button("🔙 Cancelar edição", on_click=cancelar_edicao_cliente_click)]),
            aviso_cliente,
            ft.Divider(),
            ft.Text("Lista de clientes:", weight="bold"),
            lista_clientes_col,
        ]
    )


    dd_cliente = ft.Dropdown(label="Escolha o cliente", options=[])
    dd_quarto = ft.Dropdown(label="Escolha o quarto", options=[])
    campo_checkin = ft.TextField(label="Check-in (ex: 10/08/2026)")
    campo_checkout = ft.TextField(label="Check-out (ex: 15/08/2026)")
    aviso_reserva = ft.Text("")

    
    reserva_em_edicao = {"atual": None}

    def atualizar_dropdown_clientes():
        dd_cliente.options = [
            ft.dropdown.Option(key=c.id, text=f"{c.nome} ({c.id})") for c in gerente.clientes
        ]
        page.update()

    def atualizar_dropdown_quartos(incluir_quarto=None):
        
        quartos_pra_mostrar = list(gerente.quartos_disponiveis())
        if incluir_quarto is not None and incluir_quarto not in quartos_pra_mostrar:
            quartos_pra_mostrar.append(incluir_quarto)

        dd_quarto.options = [
            ft.dropdown.Option(key=str(q.numero), text=f"Quarto {q.numero} - {q.tipo} - R$ {q.preco:.2f}")
            for q in quartos_pra_mostrar
        ]
        page.update()

    def editar_reserva_click(reserva):
        
        reserva_em_edicao["atual"] = reserva
        atualizar_dropdown_quartos(incluir_quarto=reserva.quarto)
        dd_cliente.value = reserva.cliente.id
        dd_quarto.value = str(reserva.quarto.numero)
        campo_checkin.value = reserva.checkin
        campo_checkout.value = reserva.checkout
        btn_salvar_reserva.content = "💾 Salvar edição"
        aviso_reserva.value = f"Editando reserva de {reserva.cliente.nome}..."
        aviso_reserva.color = "blue"
        mostrar_tela(tela_reserva)

    def cancelar_edicao_reserva_click(e):
        reserva_em_edicao["atual"] = None
        dd_cliente.value = None
        dd_quarto.value = None
        campo_checkin.value = ""
        campo_checkout.value = ""
        btn_salvar_reserva.content = "✅ Criar reserva"
        aviso_reserva.value = ""
        atualizar_dropdown_quartos()
        page.update()

    def criar_reserva_click(e):
        if not dd_cliente.value or not dd_quarto.value or not campo_checkin.value or not campo_checkout.value:
            aviso_reserva.value = "Erro, preencha novamente"
            aviso_reserva.color = "red"
            page.update()
            return
        
        cliente_escolhido = next(c for c in gerente.clientes if c.id == dd_cliente.value)
        quarto_escolhido = next(q for q in gerente.quartos if str(q.numero) == dd_quarto.value)

        if reserva_em_edicao["atual"] is not None:
           
            deu_certo = gerente.modificar_reserva(
                reserva_em_edicao["atual"],
                cliente_escolhido,
                quarto_escolhido,
                campo_checkin.value,
                campo_checkout.value,
            )
            if not deu_certo:
                aviso_reserva.value = "Quarto Ocupado"
                aviso_reserva.color = "red"
            else:
                aviso_reserva.value = "Reserva editada com sucesso! ✏️"
                aviso_reserva.color = "green"
                reserva_em_edicao["atual"] = None
                btn_salvar_reserva.content = "✅ Criar reserva"
                campo_checkin.value = ""
                campo_checkout.value = ""
                dd_cliente.value = None
                dd_quarto.value = None
        else:

            reserva = gerente.criar_reserva(
                cliente_escolhido, quarto_escolhido, campo_checkin.value, campo_checkout.value
            )

            if reserva is None:
                aviso_reserva.value = "Quarto Ocupado"
                aviso_reserva.color = "red"
            else:
                aviso_reserva.value = f"Reserva feita com sucesso! 🎉 (id {reserva.id})"
                aviso_reserva.color = "green"
                campo_checkin.value = ""
                campo_checkout.value = ""
                dd_cliente.value = None
                dd_quarto.value = None

        atualizar_dropdown_quartos()  
        desenhar_quartos()            
        desenhar_reservas()           
        page.update()

    btn_salvar_reserva = ft.Button("✅ Criar reserva", on_click=criar_reserva_click)

    tela_reserva = ft.Column(
        [
            ft.Text("Nova reserva 📅", size=20, weight="bold"),
            dd_cliente,
            dd_quarto,
            campo_checkin,
            campo_checkout,
            ft.Row([btn_salvar_reserva,])
        ]
    )


    lista_reservas_col = ft.Column()

    def desenhar_reservas():
        lista_reservas_col.controls.clear()

        for r in gerente.listar_reservas():
            if r.status == "Ativa":
                botoes_da_linha = ft.Row(
                    [
                        ft.Button(
                            "✏️ Editar",
                            on_click=lambda e, reserva=r: editar_reserva_click(reserva),
                        ),
                        ft.Button(
                            "❌ Cancelar",
                            on_click=lambda e, reserva=r: cancelar_click(reserva),
                        ),
                    ]
                )
            else:
                botoes_da_linha = ft.Text("cancelada", italic=True, color="grey")

            linha = ft.Container(
                content=ft.Row(
                    [
                        ft.Text(
                            f"🧾 {r.cliente.nome} | Quarto {r.quarto.numero} | "
                            f"{r.checkin} → {r.checkout} | Status: {r.status}"
                        ),
                        botoes_da_linha,
                    ],
                    alignment="spaceBetween",
                ),
                padding=8,
                border=ft.Border.all(1, "grey300"),
                border_radius=8,
                margin=ft.Margin.only(bottom=4),
            )
            lista_reservas_col.controls.append(linha)
        page.update()

    def cancelar_click(reserva):
        gerente.cancelar_reserva(reserva)
        atualizar_dropdown_quartos()
        desenhar_quartos()
        desenhar_reservas()

    tela_reservas = ft.Column(
        [
            ft.Text("Reservas feitas 📋", size=20, weight="bold"),
            lista_reservas_col,
        ]
    )


    area_conteudo = ft.Container(content=tela_inicial, expand=True)

    def mostrar_tela(nova_tela):
        area_conteudo.content = nova_tela
        page.update()

    menu_botoes = ft.Row(
        [
            ft.Button("🏠 Início", on_click=lambda e: mostrar_tela(tela_inicial)),
            ft.Button("👩 Clientes", on_click=lambda e: mostrar_tela(tela_clientes)),
            ft.Button("📅 Nova Reserva", on_click=lambda e: mostrar_tela(tela_reserva)),
            ft.Button("📋 Reservas", on_click=lambda e: mostrar_tela(tela_reservas)),
        ],
        wrap=True,
    )

    page.add(
        ft.Text("Refúgio dos Sonhos 🏨✨", size=28, weight="bold"),
        menu_botoes,
        ft.Divider(),
        area_conteudo,
    )

   
    desenhar_quartos()
    desenhar_clientes()
    atualizar_dropdown_clientes()
    atualizar_dropdown_quartos()
    desenhar_reservas()


ft.app(target=main)

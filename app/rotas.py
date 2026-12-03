from flask import Blueprint, flash, redirect, render_template, request, url_for
from app import servicos
from app.servicos import ErroRegraNegocio

bp = Blueprint("estoque", __name__)


@bp.route("/")
def index():
    insumos = servicos.listar_insumos()
    alertas_minimo = servicos.listar_alertas_estoque_minimo()
    alertas_validade = servicos.listar_alertas_validade()
    ultimas_movs = servicos.listar_movimentacoes()[:5]
    return render_template(
        "index.html",
        total_insumos=len(insumos),
        alertas_minimo=alertas_minimo,
        vencidos=alertas_validade["vencidos"],
        vence_em_breve=alertas_validade["vence_em_breve"],
        ultimas_movs=ultimas_movs,
    )


@bp.post("/popular-exemplo")
def popular_exemplo():
    criado = servicos.popular_dados_exemplo()
    if criado:
        flash("Dados de exemplo da lanchonete carregados com sucesso.", "success")
    else:
        flash("O banco já possui insumos cadastrados.", "info")
    return redirect(url_for("estoque.index"))


@bp.route("/categorias", methods=["GET", "POST"])
def categorias():
    if request.method == "POST":
        try:
            servicos.criar_categoria(request.form.get("nome"))
            flash("Categoria cadastrada com sucesso.", "success")
            return redirect(url_for("estoque.categorias"))
        except ErroRegraNegocio as erro:
            flash(str(erro), "danger")

    return render_template("categorias.html", categorias=servicos.listar_categorias())


@bp.post("/categorias/<int:categoria_id>/editar")
def editar_categoria(categoria_id):
    try:
        servicos.atualizar_categoria(categoria_id, request.form.get("nome"))
        flash("Categoria atualizada.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.categorias"))


@bp.post("/categorias/<int:categoria_id>/excluir")
def excluir_categoria(categoria_id):
    try:
        servicos.excluir_categoria(categoria_id)
        flash("Categoria excluída.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.categorias"))


@bp.route("/fornecedores", methods=["GET", "POST"])
def fornecedores():
    if request.method == "POST":
        try:
            servicos.criar_fornecedor(
                request.form.get("nome"), request.form.get("telefone", "")
            )
            flash("Fornecedor cadastrado com sucesso.", "success")
            return redirect(url_for("estoque.fornecedores"))
        except ErroRegraNegocio as erro:
            flash(str(erro), "danger")

    return render_template(
        "fornecedores.html", fornecedores=servicos.listar_fornecedores()
    )


@bp.post("/fornecedores/<int:fornecedor_id>/editar")
def editar_fornecedor(fornecedor_id):
    try:
        servicos.atualizar_fornecedor(
            fornecedor_id,
            request.form.get("nome"),
            request.form.get("telefone", ""),
        )
        flash("Fornecedor atualizado.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.fornecedores"))


@bp.post("/fornecedores/<int:fornecedor_id>/excluir")
def excluir_fornecedor(fornecedor_id):
    try:
        servicos.excluir_fornecedor(fornecedor_id)
        flash("Fornecedor excluído.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.fornecedores"))


@bp.route("/insumos", methods=["GET", "POST"])
def insumos():
    if request.method == "POST":
        try:
            servicos.criar_insumo(
                nome=request.form.get("nome"),
                unidade=request.form.get("unidade"),
                categoria_id=request.form.get("categoria_id"),
                estoque_minimo=request.form.get("estoque_minimo", "0"),
                perecivel=bool(request.form.get("perecivel")),
                fornecedor_id=request.form.get("fornecedor_id") or None,
            )
            flash("Insumo cadastrado com saldo inicial zero.", "success")
            return redirect(url_for("estoque.insumos"))
        except ErroRegraNegocio as erro:
            flash(str(erro), "danger")

    busca = request.args.get("q", "")
    return render_template(
        "insumos.html",
        insumos=servicos.listar_insumos(busca=busca),
        categorias=servicos.listar_categorias(),
        fornecedores=servicos.listar_fornecedores(),
        busca=busca,
    )


@bp.post("/insumos/<int:insumo_id>/editar")
def editar_insumo(insumo_id):
    try:
        servicos.atualizar_insumo(
            insumo_id=insumo_id,
            nome=request.form.get("nome"),
            unidade=request.form.get("unidade"),
            categoria_id=request.form.get("categoria_id"),
            estoque_minimo=request.form.get("estoque_minimo", "0"),
            perecivel=bool(request.form.get("perecivel")),
            fornecedor_id=request.form.get("fornecedor_id") or None,
        )
        flash("Insumo atualizado.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.insumos"))


@bp.post("/insumos/<int:insumo_id>/excluir")
def excluir_insumo(insumo_id):
    try:
        servicos.excluir_insumo(insumo_id)
        flash("Insumo excluído.", "success")
    except ErroRegraNegocio as erro:
        flash(str(erro), "danger")
    return redirect(url_for("estoque.insumos"))


@bp.route("/movimentacoes/<tipo>", methods=["GET", "POST"])
def movimentacao(tipo):
    tipo_limpo = tipo.lower()
    if tipo_limpo not in ("entrada", "saida", "perda"):
        flash("Tipo de movimentação inválido.", "warning")
        return redirect(url_for("estoque.index"))

    if request.method == "POST":
        insumo_id = request.form.get("insumo_id")
        quantidade = request.form.get("quantidade")
        motivo = request.form.get("motivo", "")
        data_validade = request.form.get("data_validade")
        try:
            if tipo_limpo == "entrada":
                servicos.registrar_entrada(insumo_id, quantidade, data_validade, motivo)
                flash("Entrada registrada no estoque.", "success")
            elif tipo_limpo == "saida":
                servicos.registrar_saida(insumo_id, quantidade, motivo)
                flash("Saída para uso registrada.", "success")
            else:
                servicos.registrar_perda(insumo_id, quantidade, motivo)
                flash("Perda registrada no estoque.", "warning")
            return redirect(url_for("estoque.index"))
        except ErroRegraNegocio as erro:
            flash(str(erro), "danger")

    insumo_pre_selecionado = request.args.get("insumo_id", type=int)
    qtd_pre_selecionada = request.args.get("qtd", "")
    motivo_pre_selecionado = request.args.get("motivo", "")
    return render_template(
        "movimentacao_form.html",
        tipo=tipo_limpo,
        insumos=servicos.listar_insumos(),
        insumo_pre_selecionado=insumo_pre_selecionado,
        qtd_pre_selecionada=qtd_pre_selecionada,
        motivo_pre_selecionado=motivo_pre_selecionado,
    )


@bp.route("/historico")
def historico():
    insumo_id = request.args.get("insumo_id", type=int)
    tipo = request.args.get("tipo", "")
    movimentacoes = servicos.listar_movimentacoes(insumo_id=insumo_id, tipo=tipo)
    return render_template(
        "historico.html",
        movimentacoes=movimentacoes,
        insumos=servicos.listar_insumos(),
        insumo_selecionado=insumo_id,
        tipo_selecionado=tipo,
    )

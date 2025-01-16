from flask import Flask, jsonify
from scrap_ml import buscar_produtos

app = Flask(__name__)

@app.route("/<string:busca>", methods=["GET"])
def busca_personalizada(busca):
    """
    Retorna todos os produtos relacionados à busca.
    """
    try:
        produtos = buscar_produtos(busca)
        return jsonify(produtos)
    except Exception as e:
        return jsonify({"erro": f"Ocorreu um erro ao buscar os produtos: {str(e)}"}), 500


@app.route("/<string:busca>/<int:id>", methods=["GET"])
def busca_produto_por_id(busca, id):
    """
    Retorna um produto específico da busca pelo índice.
    """
    try:
        produtos = buscar_produtos(busca)
        
        # Valida se o índice está dentro do intervalo
        n=len(produtos)
        if 0 <= id < len(produtos):
            return jsonify(produtos[id])
        else:
            return jsonify({"erro": f"Produto não encontrado. ID fora do intervalo, digite um número menor ou igual a {n}."}), 404
    except Exception as e:
        return jsonify({"erro": f"Ocorreu um erro ao buscar o produto: {str(e)}"}), 500


if __name__ == '__main__':
    app.run(debug=True)

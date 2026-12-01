CREATE DATABASE IF NOT EXISTS bd_livro_receitas;
USE bd_livro_receitas;

CREATE TABLE IF NOT EXISTS tb_usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(150),
    senha VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS tb_categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nome_categoria VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS tb_receitas (
    id_receita INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_categoria INT NOT NULL,
    nome_receita VARCHAR(150),
    instrucoes TEXT,
    FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario),
    FOREIGN KEY (id_categoria) REFERENCES tb_categorias(id_categoria)
);

CREATE TABLE IF NOT EXISTS tb_ingredientes (
    id_ingredientes INT AUTO_INCREMENT PRIMARY KEY,
    id_receita INT NOT NULL,
    id_usuario INT NOT NULL,
    id_categoria INT NOT NULL,
    nome_ingredientes VARCHAR(150),
    FOREIGN KEY (id_receita) REFERENCES tb_receitas(id_receita),
    FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario),
    FOREIGN KEY (id_categoria) REFERENCES tb_categorias(id_categoria)
);

CREATE TABLE IF NOT EXISTS tb_receitas_ingredientes (
    id_ingredientes INT,
    id_receita INT,
    id_usuario INT,
    id_categoria INT,
    quantidade VARCHAR(100),
    PRIMARY KEY (id_ingredientes, id_receita),
    FOREIGN KEY (id_ingredientes) REFERENCES tb_ingredientes(id_ingredientes),
    FOREIGN KEY (id_receita) REFERENCES tb_receitas(id_receita),
    FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario),
    FOREIGN KEY (id_categoria) REFERENCES tb_categorias(id_categoria)
);

CREATE DATABASE db_menu;
USE db_menu;

CREATE TABLE tb_usuarios (
    id_usuario SMALLINT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome_usuario VARCHAR(60) NOT NULL,
    senha VARCHAR(30) NOT NULL
);

CREATE TABLE tb_pratos (
    id_prato SMALLINT AUTO_INCREMENT PRIMARY KEY,
    nome_prato VARCHAR(60),
    descricao VARCHAR(300) NOT NULL,
    preco DECIMAL(7, 2) NOT NULL,
    categoria VARCHAR(60) NOT NULL,
    id_usuario SMALLINT NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario)
);
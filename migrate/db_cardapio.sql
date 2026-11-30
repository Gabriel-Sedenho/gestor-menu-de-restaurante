CREATE DATABASE db_menu;

USE db_menu;

CREATE TABLE tb_pratos (
    nome_prato VARCHAR(60) NOT NULL,
    descricao VARCHAR(300),
    preco DECIMAL(7),
    CONSTRAINT PK_tb_pratos PRIMARY KEY (nome_prato)
);

CREATE TABLE tb_usuarios (
    nome_usuario VARCHAR(60) NOT NULL,
    nome_prato_pedido VARCHAR(60) NOT NULL,
    senha VARCHAR(30),
    CONSTRAINT PK_tb_usuarios PRIMARY KEY (nome_usuario, nome_prato_pedido),
    CONSTRAINT FK_tb_usuarios_0 FOREIGN KEY (nome_prato_pedido) REFERENCES tb_pratos (nome_prato)
);
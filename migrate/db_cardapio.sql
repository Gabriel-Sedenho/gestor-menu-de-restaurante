CREATE DATABASE db_menu;

USE db_menu;

CREATE TABLE tb_pratos (
    nome_prato VARCHAR(60) NOT NULL,
    descricao VARCHAR(300),
    preco DECIMAL(7),
);

CREATE TABLE tb_usuarios (
    nome_usuario VARCHAR(60) NOT NULL,
    senha VARCHAR(30),
);
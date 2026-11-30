CREATE DATABASE db_menu;

USE db_menu;

CREATE TABLE tb_pratos (
    nome_prato VARCHAR(60) PRIMARY KEY,
    descricao VARCHAR(300) NOT NULL,
    preco DECIMAL(7) NOT NULL,
    categoria VARCHAR(60) NOT NULL
);

CREATE TABLE tb_usuarios (
    nome_usuario VARCHAR(60) NOT NULL PRIMARY KEY,
    senha VARCHAR(30)
);
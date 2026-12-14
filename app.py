#!/usr/bin/env python3
"""Demonstração local e isolada de SQL Injection versus consulta parametrizada.

Usa SQLite em memória, dados fictícios e não abre portas de rede.
"""

import argparse
import sqlite3
from typing import Sequence


def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )
    connection.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [
            ("alice", "senha123"),
            ("bob", "senha456"),
        ],
    )
    return connection


def authenticate_vulnerable(
    connection: sqlite3.Connection, username: str, password: str
) -> Sequence[tuple]:
    # INTENCIONALMENTE VULNERÁVEL: concatenação de entrada na instrução SQL.
    query = (
        "SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchall()


def authenticate_secure(
    connection: sqlite3.Connection, username: str, password: str
) -> Sequence[tuple]:
    # SEGURO: os valores são vinculados separadamente à consulta.
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchall()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Laboratório local: comparação de SQL Injection e parametrização."
    )
    parser.add_argument(
        "--mode",
        choices=("vulnerable", "secure"),
        required=True,
        help="Escolha a implementação vulnerável ou a parametrizada.",
    )
    parser.add_argument("--username", required=True, help="Usuário fictício.")
    parser.add_argument("--password", required=True, help="Senha fictícia.")
    args = parser.parse_args()

    connection = create_database()
    try:
        if args.mode == "vulnerable":
            results = authenticate_vulnerable(
                connection, args.username, args.password
            )
            print("[MODO VULNERÁVEL] Consulta construída por concatenação.")
        else:
            results = authenticate_secure(connection, args.username, args.password)
            print("[MODO SEGURO] Consulta parametrizada.")

        if results:
            print(f"Autenticação aceita. Registros retornados: {len(results)}")
            for user_id, username in results:
                print(f"- id={user_id}, username={username}")
        else:
            print("Autenticação recusada. Nenhum registro correspondente.")
    except sqlite3.Error as error:
        print(f"Erro SQLite: {error}")
        return 1
    finally:
        connection.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

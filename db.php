<?php

function getDatabase(): PDO {
  $databasePath = __DIR__ . "/clinic.sqlite";

  $database = new PDO("sqlite:" . $databasePath);
  $database->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
  $database->exec(
    "CREATE TABLE IF NOT EXISTS appointments (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      patient_name TEXT NOT NULL,
      email TEXT NOT NULL,
      phone TEXT NOT NULL,
      preferred_date TEXT NOT NULL,
      service TEXT NOT NULL,
      created_at TEXT NOT NULL
    )"
  );

  return $database;
}

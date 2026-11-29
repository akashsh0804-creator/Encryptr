CREATE DATABASE IF NOT EXISTS encryptr
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE encryptr;

CREATE TABLE IF NOT EXISTS file_operations (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    operation ENUM('ENCRYPT', 'DECRYPT', 'TEXT_ENCRYPT', 'TEXT_DECRYPT') NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    algorithm VARCHAR(40) NOT NULL,
    status ENUM('SUCCESS', 'FAILED') NOT NULL,
    input_size BIGINT UNSIGNED NULL,
    output_size BIGINT UNSIGNED NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_file_operations_created_at (created_at),
    INDEX idx_file_operations_operation (operation)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

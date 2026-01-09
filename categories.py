CATEGORIES = {
    "files": {
        "description": "Archivos sensibles y documentos",
        "operators": ["filetype", "ext"],
        "patterns": [
            "env", "conf", "ini", "cfg",
            "bak", "old", "backup",
            "sql", "log", "json", "yml"
        ]
    },

    "credentials": {
        "description": "Credenciales y secretos",
        "operators": ["intext"],
        "patterns": [
            "password=",
            "pwd=",
            "DB_PASSWORD",
            "DB_USER",
            "api_key",
            "apikey",
            "access_token",
            "secret_key",
            "BEGIN RSA PRIVATE KEY",
            "eyJhbGci"
        ]
    },

    "admin_panels": {
        "description": "Paneles de administración",
        "operators": ["intitle", "inurl"],
        "patterns": [
            "admin",
            "login",
            "dashboard",
            "wp-admin",
            "phpmyadmin"
        ]
    },

    "directories": {
        "description": "Directorios abiertos",
        "operators": ["intitle"],
        "patterns": [
            "index of",
            "parent directory"
        ]
    },

    "logs_errors": {
        "description": "Logs y errores",
        "operators": ["intext", "filetype"],
        "patterns": [
            "Fatal error",
            "Stack trace",
            "Exception",
            "error_log"
        ]
    },

    "apis": {
        "description": "APIs expuestas",
        "operators": ["inurl", "intitle"],
        "patterns": [
            "/api",
            "swagger",
            "openapi",
            "v1",
            "v2"
        ]
    },

    "repos": {
        "description": "Repositorios y código expuesto",
        "operators": ["inurl", "intext"],
        "patterns": [
            ".git",
            ".env",
            "Dockerfile",
            "Jenkinsfile"
        ]
    },

    "osint_people": {
        "description": "Información pública de personas",
        "operators": ["intext"],
        "patterns": [
            "@gmail.com",
            "@hotmail.com",
            "@outlook.com",
            "curriculum vitae",
            "resume",
            "tel:",
            "cv.pdf"
        ]

    }
}

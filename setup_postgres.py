import psycopg2
from psycopg2 import sql
import os
from dotenv import load_dotenv

load_dotenv()

def setup_database():
    """Create the PostgreSQL database if it doesn't exist"""
    
    db_name = os.getenv('DB_NAME', 'healthcare_db')
    db_user = os.getenv('DB_USER', 'postgres')
    db_password = os.getenv('DB_PASSWORD', 'postgres')
    db_host = os.getenv('DB_HOST', 'localhost')
    db_port = os.getenv('DB_PORT', '5432')
    
    print("=" * 50)
    print("PostgreSQL Database Setup")
    print("=" * 50)
    print(f"Database: {db_name}")
    print(f"User: {db_user}")
    print(f"Host: {db_host}")
    print(f"Port: {db_port}")
    print("=" * 50)
    
    try:
        # Connect to PostgreSQL server (default database)
        print("\n[1/3] Connecting to PostgreSQL server...")
        conn = psycopg2.connect(
            dbname='postgres',
            user=db_user,
            password=db_password,
            host=db_host,
            port=db_port
        )
        conn.autocommit = True
        cursor = conn.cursor()
        print("✓ Connected successfully!")
        
        # Check if database exists
        print(f"\n[2/3] Checking if database '{db_name}' exists...")
        cursor.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s",
            (db_name,)
        )
        exists = cursor.fetchone()
        
        if exists:
            print(f"✓ Database '{db_name}' already exists!")
        else:
            # Create database
            print(f"Creating database '{db_name}'...")
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier(db_name)
                )
            )
            print(f"✓ Database '{db_name}' created successfully!")
        
        cursor.close()
        conn.close()
        
        # Test connection to the healthcare database
        print(f"\n[3/3] Testing connection to '{db_name}'...")
        conn = psycopg2.connect(
            dbname=db_name,
            user=db_user,
            password=db_password,
            host=db_host,
            port=db_port
        )
        print(f"✓ Successfully connected to '{db_name}'!")
        conn.close()
        
        print("\n" + "=" * 50)
        print("✓ PostgreSQL setup completed successfully!")
        print("=" * 50)
        print("\nNext steps:")
        print("1. Run: python main.py migrate")
        print("2. Run: python main.py runserver")
        print("=" * 50)
        
        return True
        
    except psycopg2.OperationalError as e:
        print(f"\n✗ Error: Could not connect to PostgreSQL")
        print(f"Details: {e}")
        print("\nPlease ensure:")
        print("1. PostgreSQL is installed and running")
        print("2. The credentials in .env file are correct")
        print("3. PostgreSQL is accepting connections")
        return False
        
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return False


if __name__ == '__main__':
    setup_database()

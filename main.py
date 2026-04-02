"""
main.py
Entry point for SQL to MongoDB Transpiler
Reads SQL from file, parses it, and outputs AST and UAST as JSON
"""

import sys
import json
import argparse
from sql_parser.sql_parser import SQLParser, SQLSyntaxError
from sql_parser.ast_builder import build_ast
from ast_to_uast import convert_ast_to_uast  # AST to UAST converter
from transformer.sql_to_mongo import generate_mongo_query  # MongoDB query generator


def parse_sql_query(sql_query, output_file=None, output_uast_file=None, output_mongo_file=None, show_output=True):
    """
    Parse SQL query and return AST, UAST, and MongoDB query
    
    Args:
        sql_query (str): SQL query string
        output_file (str): Path to output AST JSON file (optional)
        output_uast_file (str): Path to output UAST JSON file (optional)
        output_mongo_file (str): Path to output MongoDB query file (optional)
        show_output (bool): Whether to display results
        
    Returns:
        tuple: (ast_dict, uast_dict, mongo_query_string)
    """
    if show_output:
        print("\n" + "=" * 60)
        print("🚀 SQL to MongoDB Transpiler")
        print("=" * 60 + "\n")
    
    try:
        # Step 1: Initialize parser
        parser = SQLParser()
        
        # Step 2: Parse SQL query
        if show_output:
            print(f"� Parsing SQL: {sql_query}")
        parse_tree = parser.parse(sql_query)
        
        # Step 3: Build AST from parse tree
        print("🔨 Building Abstract Syntax Tree...")
        ast = build_ast(parse_tree)
        
        # Step 4: Save AST as JSON (if output file specified)
        if output_file:
            print(f"💾 Saving AST to: {output_file}")
            with open(output_file, 'w') as f:
                json.dump(ast, f, indent=2)
        
        # Step 5: Display AST result
        if show_output:
            print("\n✅ Success! AST generated successfully.\n")
            print("📄 Generated AST:")
            print("-" * 60)
            print(json.dumps(ast, indent=2))
            print("-" * 60)
        
        # Step 6: Convert AST to UAST (NEW)
        if show_output:
            print("\n🔄 Converting to Unified AST (UAST)...")
        uast = convert_ast_to_uast(ast)
        
        # Step 7: Save UAST as JSON (if output file specified)
        if output_uast_file:
            print(f"💾 Saving UAST to: {output_uast_file}")
            with open(output_uast_file, 'w') as f:
                json.dump(uast, f, indent=2)
        
        # Step 8: Display UAST result (if show_output)
        if show_output:
            print("\n✅ UAST generated successfully.\n")
            print("📄 Generated UAST:")
            print("-" * 60)
            print(json.dumps(uast, indent=2))
            print("-" * 60)
        
        # Step 9: Generate MongoDB query
        if show_output:
            print("\n🔄 Generating MongoDB query...")
        mongo_query = generate_mongo_query(uast)
        
        # Step 10: Save MongoDB query to file (if specified)
        if output_mongo_file:
            print(f"💾 Saving MongoDB query to: {output_mongo_file}")
            with open(output_mongo_file, 'w') as f:
                f.write(mongo_query)
        
        # Step 11: Display MongoDB query result (if show_output)
        if show_output:
            print("\n✅ MongoDB query generated successfully.\n")
            print("📄 Generated MongoDB Query:")
            print("-" * 60)
            print(mongo_query)
            print("-" * 60)
        
        return ast, uast, mongo_query
        
    except SQLSyntaxError as e:
        if show_output:
            print(f"\n❌ SQL Syntax Error:")
            print(str(e))
            print("\nPlease fix the SQL syntax and try again.")
        raise
        
    except ValueError as e:
        if show_output:
            print(f"\n❌ UAST Conversion Error: {e}")
        raise
        
    except Exception as e:
        if show_output:
            print(f"\n❌ Unexpected error: {e}")
            import traceback
            traceback.print_exc()
        raise


def main():
    """
    Main function - parse command line arguments and run parser
    """
    # Setup command line argument parser
    arg_parser = argparse.ArgumentParser(
        description='SQL to MongoDB Transpiler - Parse SQL queries into AST and UAST',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "SELECT name FROM users WHERE age > 25"
  python main.py "SELECT * FROM products LIMIT 10" --output ast.json --uast uast.json
  python main.py --interactive
        """
    )
    
    arg_parser.add_argument(
        'query',
        nargs='?',
        help='SQL query to parse (if not provided, enters interactive mode)'
    )
    
    arg_parser.add_argument(
        '-o', '--output',
        help='Output AST JSON file (optional)'
    )
    
    arg_parser.add_argument(
        '--uast',
        help='Output UAST JSON file (optional)'
    )
    
    arg_parser.add_argument(
        '--mongo',
        help='Output MongoDB query file (optional)'
    )
    
    arg_parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Run in interactive mode'
    )
    
    # Parse arguments
    args = arg_parser.parse_args()
    
    # Interactive mode
    if args.interactive or not args.query:
        run_interactive_mode()
    else:
        # Parse single query
        try:
            ast, uast, mongo_query = parse_sql_query(
                args.query, 
                args.output, 
                args.uast,
                args.mongo
            )
            
            print("\n" + "=" * 60)
            print("✨ Parsing completed successfully!")
            if args.output:
                print(f"   AST saved to: {args.output}")
            if args.uast:
                print(f"   UAST saved to: {args.uast}")
            if args.mongo:
                print(f"   MongoDB query saved to: {args.mongo}")
            print("=" * 60 + "\n")
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            sys.exit(1)


def run_interactive_mode():
    """
    Interactive mode for parsing multiple SQL queries
    """
    print("\n" + "=" * 60)
    print("🔄 Interactive SQL Parser Mode")
    print("=" * 60)
    print("Enter SQL queries (or 'quit', 'exit', 'q' to exit):")
    print("Supported: SELECT, FROM, WHERE, JOIN, LIMIT")
    print("-" * 60)
    
    while True:
        try:
            # Get user input
            query = input("\nSQL> ").strip()
            
            # Check for exit commands
            if query.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            # Skip empty input
            if not query:
                continue
            
            # Parse the query
            ast, uast, mongo_query = parse_sql_query(query, show_output=True)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again with a valid SQL query.")
            continue


if __name__ == "__main__":
    main()
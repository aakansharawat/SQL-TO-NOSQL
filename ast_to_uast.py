"""
ast_to_uast.py
==============
AST to Unified AST (UAST) Converter

This module normalizes SQL Abstract Syntax Tree (AST) into a unified format
that's ready for MongoDB code generation.

Part of: SQL to MongoDB Transpiler
Author: Team Codecrew
"""

import json


class ASTToUASTConverter:
    """
    Converts SQL AST to Unified AST (UAST) format.
    
    This normalization layer prepares the AST for MongoDB code generation
    by converting SQL-specific structures to MongoDB-friendly format.
    """
    
    # SQL operator to MongoDB operator mapping
    OPERATOR_MAP = {
        ">": "$gt",      # Greater than
        "<": "$lt",      # Less than
        "=": "$eq",      # Equal
        ">=": "$gte",    # Greater than or equal
        "<=": "$lte",    # Less than or equal
        "!=": "$ne",     # Not equal
        "<>": "$ne"      # Not equal (alternative syntax)
    }
    
    def convert(self, ast_dict):
        """
        Main conversion function: AST → UAST
        
        Args:
            ast_dict (dict): AST from SQL parser
            
        Returns:
            dict: Unified AST ready for MongoDB generation
            
        Raises:
            ValueError: If AST is invalid or query type unsupported
            
        Example:
            >>> converter = ASTToUASTConverter()
            >>> ast = {"type": "SELECT", "table": "users", "columns": ["*"]}
            >>> uast = converter.convert(ast)
            >>> print(uast)
            {"operation": "SELECT", "collection": "users", "projection": "*"}
        """
        # Validate input
        self._validate_ast(ast_dict)
        
        # Initialize UAST
        uast = {
            "operation": "SELECT"
        }
        
        # Extract and convert components
        uast["collection"] = self._extract_collection(ast_dict)
        uast["projection"] = self._extract_projection(ast_dict)
        
        # Optional components (only add if present)
        filter_clause = self._extract_filter(ast_dict)
        if filter_clause is not None:
            uast["filter"] = filter_clause
        
        limit_value = self._extract_limit(ast_dict)
        if limit_value is not None:
            uast["limit"] = limit_value
        
        return uast
    
    def _validate_ast(self, ast_dict):
        """
        Validate the input AST structure
        
        Args:
            ast_dict: Input to validate
            
        Raises:
            ValueError: If AST is invalid
        """
        if not isinstance(ast_dict, dict):
            raise ValueError("AST must be a dictionary")
        
        query_type = ast_dict.get("type")
        if not query_type:
            raise ValueError("AST must have a 'type' field")
        
        if query_type != "SELECT":
            raise ValueError(
                f"Unsupported query type: '{query_type}'. "
                f"Only SELECT queries are supported in this MVP version."
            )
    
    def _extract_collection(self, ast_dict):
        """
        Extract collection name (MongoDB equivalent of SQL table)
        
        Args:
            ast_dict (dict): AST
            
        Returns:
            str: Collection name
            
        Raises:
            ValueError: If no table specified
        """
        table = ast_dict.get("table")
        
        if not table:
            raise ValueError("No table specified in SELECT query")
        
        return table
    
    def _extract_projection(self, ast_dict):
        """
        Extract projection (columns to select)
        
        MongoDB projection can be:
        - "*" for all fields
        - List of specific field names
        
        Args:
            ast_dict (dict): AST
            
        Returns:
            str or list: "*" for all columns, or list of column names
        """
        columns = ast_dict.get("columns", [])
        
        # No columns specified → default to all
        if not columns:
            return "*"
        
        # Check if SELECT *
        if columns == ["*"] or columns == "*":
            return "*"
        
        # Return list of specific columns
        return columns
    
    def _extract_filter(self, ast_dict):
        """
        Convert SQL WHERE clause to MongoDB filter
        
        SQL: WHERE age > 25
        MongoDB: {"age": {"$gt": 25}}
        
        Args:
            ast_dict (dict): AST
            
        Returns:
            dict or None: MongoDB filter object, or None if no WHERE clause
        """
        where_clause = ast_dict.get("where")
        
        # No WHERE clause
        if not where_clause:
            return None
        
        # Extract WHERE components
        column = where_clause.get("column")
        operator = where_clause.get("operator")
        value = where_clause.get("value")
        
        # Validate components
        if not column or not operator:
            return None
        
        # Convert SQL operator to MongoDB operator
        mongo_operator = self._convert_operator(operator)
        
        # Build MongoDB filter
        if mongo_operator == "$eq":
            # MongoDB allows simple syntax for equality
            # {field: value} instead of {field: {$eq: value}}
            return {column: value}
        else:
            # Other operators need explicit syntax
            return {column: {mongo_operator: value}}
    
    def _convert_operator(self, sql_operator):
        """
        Convert SQL comparison operator to MongoDB operator
        
        Args:
            sql_operator (str): SQL operator (e.g., ">", "<=")
            
        Returns:
            str: MongoDB operator (e.g., "$gt", "$lte")
        """
        # Look up in mapping, default to $eq if not found
        return self.OPERATOR_MAP.get(sql_operator, "$eq")
    
    def _extract_limit(self, ast_dict):
        """
        Extract LIMIT value (pagination)
        
        Args:
            ast_dict (dict): AST
            
        Returns:
            int or None: Limit value as integer, or None if not specified
        """
        limit = ast_dict.get("limit")
        
        if limit is None:
            return None
        
        # Convert to integer (handle both int and string)
        try:
            return int(limit)
        except (ValueError, TypeError):
            # Invalid limit value - ignore it
            return None


# Convenience function for simple usage
def convert_ast_to_uast(ast_dict):
    """
    Convenience function to convert AST to UAST
    
    Args:
        ast_dict (dict): AST from SQL parser
        
    Returns:
        dict: Unified AST
        
    Example:
        >>> ast = {"type": "SELECT", "table": "users", "columns": ["name"]}
        >>> uast = convert_ast_to_uast(ast)
    """
    converter = ASTToUASTConverter()
    return converter.convert(ast_dict)


# ============================================================================
# TEST SUITE
# ============================================================================

def run_tests():
    """Run comprehensive test suite"""
    
    print("=" * 70)
    print("AST → UAST CONVERTER - TEST SUITE")
    print("=" * 70)
    
    converter = ASTToUASTConverter()
    test_number = 0
    
    # Test 1: Basic SELECT with WHERE and LIMIT
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Basic SELECT with WHERE and LIMIT")
    print('='*70)
    
    ast1 = {
        "type": "SELECT",
        "columns": ["name", "age"],
        "table": "users",
        "where": {
            "column": "age",
            "operator": ">",
            "value": 25
        },
        "limit": 5
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast1, indent=2))
    
    uast1 = converter.convert(ast1)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast1, indent=2))
    
    # Verify expected output
    expected1 = {
        "operation": "SELECT",
        "collection": "users",
        "projection": ["name", "age"],
        "filter": {"age": {"$gt": 25}},
        "limit": 5
    }
    assert uast1 == expected1, "Test 1 failed"
    print("\n✅ Test 1 PASSED")
    
    
    # Test 2: SELECT * (all columns)
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: SELECT * (all columns)")
    print('='*70)
    
    ast2 = {
        "type": "SELECT",
        "columns": ["*"],
        "table": "products"
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast2, indent=2))
    
    uast2 = converter.convert(ast2)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast2, indent=2))
    
    expected2 = {
        "operation": "SELECT",
        "collection": "products",
        "projection": "*"
    }
    assert uast2 == expected2, "Test 2 failed"
    print("\n✅ Test 2 PASSED")
    
    
    # Test 3: SELECT without WHERE clause
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: SELECT without WHERE clause")
    print('='*70)
    
    ast3 = {
        "type": "SELECT",
        "columns": ["id", "name", "email"],
        "table": "customers",
        "limit": 10
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast3, indent=2))
    
    uast3 = converter.convert(ast3)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast3, indent=2))
    
    expected3 = {
        "operation": "SELECT",
        "collection": "customers",
        "projection": ["id", "name", "email"],
        "limit": 10
    }
    assert uast3 == expected3, "Test 3 failed"
    print("\n✅ Test 3 PASSED")
    
    
    # Test 4: SELECT without LIMIT
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: SELECT without LIMIT")
    print('='*70)
    
    ast4 = {
        "type": "SELECT",
        "columns": ["product_name", "price"],
        "table": "inventory",
        "where": {
            "column": "price",
            "operator": "<=",
            "value": 100
        }
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast4, indent=2))
    
    uast4 = converter.convert(ast4)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast4, indent=2))
    
    expected4 = {
        "operation": "SELECT",
        "collection": "inventory",
        "projection": ["product_name", "price"],
        "filter": {"price": {"$lte": 100}}
    }
    assert uast4 == expected4, "Test 4 failed"
    print("\n✅ Test 4 PASSED")
    
    
    # Test 5: Equality operator (simplified MongoDB syntax)
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Equality operator (= becomes simple syntax)")
    print('='*70)
    
    ast5 = {
        "type": "SELECT",
        "columns": ["*"],
        "table": "orders",
        "where": {
            "column": "status",
            "operator": "=",
            "value": "completed"
        }
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast5, indent=2))
    
    uast5 = converter.convert(ast5)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast5, indent=2))
    
    expected5 = {
        "operation": "SELECT",
        "collection": "orders",
        "projection": "*",
        "filter": {"status": "completed"}  # Simple syntax for equality
    }
    assert uast5 == expected5, "Test 5 failed"
    print("\n✅ Test 5 PASSED")
    
    
    # Test 6: Different operators (>=, <, !=)
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Different comparison operators")
    print('='*70)
    
    ast6_gte = {
        "type": "SELECT",
        "columns": ["name"],
        "table": "users",
        "where": {"column": "score", "operator": ">=", "value": 80}
    }
    
    ast6_lt = {
        "type": "SELECT",
        "columns": ["name"],
        "table": "users",
        "where": {"column": "age", "operator": "<", "value": 18}
    }
    
    ast6_ne = {
        "type": "SELECT",
        "columns": ["name"],
        "table": "users",
        "where": {"column": "status", "operator": "!=", "value": "banned"}
    }
    
    print("\n📥 INPUT AST (>= operator):")
    print(json.dumps(ast6_gte, indent=2))
    uast6_gte = converter.convert(ast6_gte)
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast6_gte, indent=2))
    assert uast6_gte["filter"]["score"]["$gte"] == 80
    
    print("\n📥 INPUT AST (< operator):")
    print(json.dumps(ast6_lt, indent=2))
    uast6_lt = converter.convert(ast6_lt)
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast6_lt, indent=2))
    assert uast6_lt["filter"]["age"]["$lt"] == 18
    
    print("\n📥 INPUT AST (!= operator):")
    print(json.dumps(ast6_ne, indent=2))
    uast6_ne = converter.convert(ast6_ne)
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast6_ne, indent=2))
    assert uast6_ne["filter"]["status"]["$ne"] == "banned"
    
    print("\n✅ Test 6 PASSED")
    
    
    # Test 7: Minimal query (just table and columns)
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Minimal query (no WHERE, no LIMIT)")
    print('='*70)
    
    ast7 = {
        "type": "SELECT",
        "columns": ["id", "title"],
        "table": "posts"
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast7, indent=2))
    
    uast7 = converter.convert(ast7)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast7, indent=2))
    
    expected7 = {
        "operation": "SELECT",
        "collection": "posts",
        "projection": ["id", "title"]
    }
    assert uast7 == expected7, "Test 7 failed"
    print("\n✅ Test 7 PASSED")
    
    
    # Test 8: Error handling - unsupported query type
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Error handling - unsupported query type")
    print('='*70)
    
    ast8 = {
        "type": "INSERT",
        "table": "users",
        "values": ["John", 25]
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast8, indent=2))
    
    try:
        uast8 = converter.convert(ast8)
        print("\n❌ Test 8 FAILED - should have raised ValueError")
    except ValueError as e:
        print(f"\n📤 Correctly raised error: {e}")
        print("\n✅ Test 8 PASSED")
    
    
    # Test 9: Error handling - missing table
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: Error handling - missing table")
    print('='*70)
    
    ast9 = {
        "type": "SELECT",
        "columns": ["*"]
        # Missing "table" field
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast9, indent=2))
    
    try:
        uast9 = converter.convert(ast9)
        print("\n❌ Test 9 FAILED - should have raised ValueError")
    except ValueError as e:
        print(f"\n📤 Correctly raised error: {e}")
        print("\n✅ Test 9 PASSED")
    
    
    # Test 10: String value in WHERE clause
    test_number += 1
    print(f"\n{'='*70}")
    print(f"TEST {test_number}: String values in WHERE clause")
    print('='*70)
    
    ast10 = {
        "type": "SELECT",
        "columns": ["name", "email"],
        "table": "users",
        "where": {
            "column": "country",
            "operator": "=",
            "value": "USA"
        }
    }
    
    print("\n📥 INPUT AST:")
    print(json.dumps(ast10, indent=2))
    
    uast10 = converter.convert(ast10)
    
    print("\n📤 OUTPUT UAST:")
    print(json.dumps(uast10, indent=2))
    
    expected10 = {
        "operation": "SELECT",
        "collection": "users",
        "projection": ["name", "email"],
        "filter": {"country": "USA"}
    }
    assert uast10 == expected10, "Test 10 failed"
    print("\n✅ Test 10 PASSED")
    
    
    # Summary
    print(f"\n{'='*70}")
    print("TEST SUMMARY")
    print('='*70)
    print(f"\n✅ All {test_number} tests PASSED!")
    print("\nConverter is working correctly and ready for integration.")
    print('='*70)


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    run_tests()

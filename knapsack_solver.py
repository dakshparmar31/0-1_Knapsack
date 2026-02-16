"""
0/1 Knapsack Problem Solver
Design and Analysis of Algorithms Project
Demonstrates Greedy vs Dynamic Programming approaches
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go


def greedy_knapsack(capacity, weights, values, n):
    """
    Greedy Approach: Sort items by value/weight ratio
    This approach doesn't guarantee optimal solution for 0/1 knapsack
    
    Args:
        capacity: Maximum weight capacity of knapsack
        weights: List of item weights
        values: List of item values
        n: Number of items
    
    Returns:
        total_value: Total value obtained
        selected_items: List of selected item indices
    """
    # Create list of (index, value/weight ratio)
    ratio = [(i, values[i] / weights[i]) for i in range(n)]
    
    # Sort items by ratio in descending order
    ratio.sort(key=lambda x: x[1], reverse=True)
    
    total_value = 0
    current_weight = 0
    selected_items = []
    
    # Greedily select items based on highest ratio
    for index, _ in ratio:
        if current_weight + weights[index] <= capacity:
            selected_items.append(index)
            current_weight += weights[index]
            total_value += values[index]
    
    return total_value, sorted(selected_items)


def dynamic_programming_knapsack(capacity, weights, values, n):
    """
    Dynamic Programming Approach: Optimal solution for 0/1 knapsack
    Uses a 2D DP table to find maximum value
    
    Args:
        capacity: Maximum weight capacity of knapsack
        weights: List of item weights
        values: List of item values
        n: Number of items
    
    Returns:
        total_value: Maximum value obtained
        selected_items: List of selected item indices
    """
    # Create DP table: dp[i][w] = max value with first i items and capacity w
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            # If current item's weight exceeds capacity, skip it
            if weights[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
            else:
                # Max of (not including item, including item)
                dp[i][w] = max(
                    dp[i - 1][w],  # Don't include current item
                    dp[i - 1][w - weights[i - 1]] + values[i - 1]  # Include current item
                )
    
    # Backtrack to find selected items
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        # If value changed from previous row, item was included
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i - 1)
            w -= weights[i - 1]
    
    selected_items.reverse()
    total_value = dp[n][capacity]
    
    return total_value, selected_items


def create_comparison_chart(greedy_value, dp_value):
    """
    Create a bar chart comparing Greedy vs DP total values
    
    Args:
        greedy_value: Total value from greedy approach
        dp_value: Total value from DP approach
    
    Returns:
        Plotly figure object
    """
    fig = go.Figure(data=[
        go.Bar(
            x=['Greedy Method', 'Dynamic Programming'],
            y=[greedy_value, dp_value],
            marker_color=['#FF6B6B', '#4ECDC4'],
            text=[f'${greedy_value}', f'${dp_value}'],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title='Total Value Comparison: Greedy vs Dynamic Programming',
        xaxis_title='Algorithm',
        yaxis_title='Total Value',
        height=400,
        showlegend=False
    )
    
    return fig


def main():
    """
    Main function to run the Streamlit application
    """
    # Page configuration
    st.set_page_config(
        page_title="0/1 Knapsack Solver",
        page_icon="🎒",
        layout="wide"
    )
    
    # Header
    st.title("🎒 0/1 Knapsack Problem Solver")
    st.markdown("""
    **Design and Analysis of Algorithms Project**  
    Compare Greedy vs Dynamic Programming approaches for the 0/1 Knapsack Problem
    """)
    
    st.divider()
    
    # Sidebar for inputs
    st.sidebar.header("⚙️ Problem Configuration")
    
    # Input: Knapsack Capacity
    capacity = st.sidebar.number_input(
        "Knapsack Capacity",
        min_value=1,
        max_value=1000,
        value=50,
        help="Maximum weight the knapsack can hold"
    )
    
    # Input: Item Weights
    weights_input = st.sidebar.text_input(
        "Item Weights (comma-separated)",
        value="10, 20, 30",
        help="Enter weights separated by commas. Example: 10, 20, 30"
    )
    
    # Input: Item Values
    values_input = st.sidebar.text_input(
        "Item Values (comma-separated)",
        value="60, 100, 120",
        help="Enter values separated by commas. Example: 60, 100, 120"
    )
    
    # Add example datasets
    st.sidebar.divider()
    st.sidebar.subheader("📚 Example Datasets")
    
    if st.sidebar.button("Load Example 1: DP Wins"):
        st.session_state.example_weights = "10, 20, 30"
        st.session_state.example_values = "60, 100, 120"
        st.session_state.example_capacity = 50
        st.rerun()
    
    if st.sidebar.button("Load Example 2: Greedy Fails"):
        st.session_state.example_weights = "1, 2, 3"
        st.session_state.example_values = "6, 10, 12"
        st.session_state.example_capacity = 5
        st.rerun()
    
    # Apply example if loaded
    if 'example_weights' in st.session_state:
        weights_input = st.session_state.example_weights
        values_input = st.session_state.example_values
        capacity = st.session_state.example_capacity
        del st.session_state.example_weights
        del st.session_state.example_values
        del st.session_state.example_capacity
    
    # Solve button
    solve_button = st.sidebar.button("🚀 Solve Problem", type="primary", use_container_width=True)
    
    # Main content area
    if solve_button:
        try:
            # Parse inputs
            weights = [int(w.strip()) for w in weights_input.split(',')]
            values = [int(v.strip()) for v in values_input.split(',')]
            n = len(weights)
            
            # Validation
            if len(weights) != len(values):
                st.error("⚠️ Error: Number of weights must equal number of values!")
                return
            
            if n == 0:
                st.error("⚠️ Error: Please enter at least one item!")
                return
            
            if any(w <= 0 for w in weights) or any(v <= 0 for v in values):
                st.error("⚠️ Error: All weights and values must be positive!")
                return
            
            # Display input summary
            st.subheader("📋 Problem Summary")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Knapsack Capacity", f"{capacity} kg")
            with col2:
                st.metric("Number of Items", n)
            with col3:
                avg_ratio = sum(values[i] / weights[i] for i in range(n)) / n
                st.metric("Avg Value/Weight Ratio", f"{avg_ratio:.2f}")
            
            # Create items dataframe
            items_df = pd.DataFrame({
                'Item #': [f"Item {i}" for i in range(n)],
                'Weight': weights,
                'Value': values,
                'Value/Weight Ratio': [f"{values[i] / weights[i]:.2f}" for i in range(n)]
            })
            st.dataframe(items_df, use_container_width=True, hide_index=True)
            
            st.divider()
            
            # Solve using both methods
            greedy_value, greedy_items = greedy_knapsack(capacity, weights, values, n)
            dp_value, dp_items = dynamic_programming_knapsack(capacity, weights, values, n)
            
            # Display results side by side
            st.subheader("📊 Algorithm Comparison Results")
            
            col1, col2 = st.columns(2)
            
            # Greedy Method Results
            with col1:
                st.markdown("### 🔴 Greedy Method")
                st.info("**Strategy:** Select items with highest value/weight ratio first")
                
                st.metric("Total Value", f"${greedy_value}")
                
                if greedy_items:
                    greedy_weight = sum(weights[i] for i in greedy_items)
                    st.metric("Total Weight", f"{greedy_weight} kg")
                    
                    st.markdown("**Selected Items:**")
                    greedy_results = pd.DataFrame({
                        'Item': [f"Item {i}" for i in greedy_items],
                        'Weight': [weights[i] for i in greedy_items],
                        'Value': [values[i] for i in greedy_items]
                    })
                    st.dataframe(greedy_results, hide_index=True)
                else:
                    st.warning("No items selected")
            
            # Dynamic Programming Results
            with col2:
                st.markdown("### 🟢 Dynamic Programming")
                st.success("**Strategy:** Optimal solution using DP table")
                
                st.metric("Total Value", f"${dp_value}")
                
                if dp_items:
                    dp_weight = sum(weights[i] for i in dp_items)
                    st.metric("Total Weight", f"{dp_weight} kg")
                    
                    st.markdown("**Selected Items:**")
                    dp_results = pd.DataFrame({
                        'Item': [f"Item {i}" for i in dp_items],
                        'Weight': [weights[i] for i in dp_items],
                        'Value': [values[i] for i in dp_items]
                    })
                    st.dataframe(dp_results, hide_index=True)
                else:
                    st.warning("No items selected")
            
            st.divider()
            
            # Comparison visualization
            st.subheader("📈 Visual Comparison")
            fig = create_comparison_chart(greedy_value, dp_value)
            st.plotly_chart(fig, use_container_width=True)
            
            # Analysis
            st.divider()
            st.subheader("🔍 Analysis")
            
            if dp_value > greedy_value:
                difference = dp_value - greedy_value
                percentage = (difference / dp_value) * 100
                st.error(f"""
                **Greedy Method Failed!** ❌  
                - Dynamic Programming found a better solution
                - Difference: ${difference} ({percentage:.1f}% better)
                - This demonstrates why greedy doesn't work for 0/1 Knapsack
                """)
            elif dp_value == greedy_value:
                st.success(f"""
                **Both Methods Achieved Same Result!** ✅  
                - Total Value: ${dp_value}
                - For this particular input, greedy happened to find the optimal solution
                - However, DP is guaranteed to always find the optimal solution
                """)
            
            # Complexity analysis
            with st.expander("⏱️ Time Complexity Analysis"):
                st.markdown(f"""
                **Greedy Method:**
                - Time Complexity: O(n log n) for sorting + O(n) for selection = **O(n log n)**
                - Space Complexity: O(n)
                - For this problem: ~{n} * log({n}) ≈ {n * (n.bit_length() - 1)} operations
                
                **Dynamic Programming:**
                - Time Complexity: O(n × W) where W is capacity = **O({n} × {capacity})**
                - Space Complexity: O(n × W)
                - For this problem: {n} × {capacity} = **{n * capacity} operations**
                
                **Note:** While DP has higher complexity, it guarantees the optimal solution!
                """)
            
        except ValueError:
            st.error("⚠️ Error: Please enter valid comma-separated integers for weights and values!")
        except Exception as e:
            st.error(f"⚠️ An error occurred: {str(e)}")
    
    else:
        # Instructions when no solution is computed
        st.info("👈 Configure the problem parameters in the sidebar and click '🚀 Solve Problem' to see results!")
        
        st.markdown("""
        ### 📖 About the 0/1 Knapsack Problem
        
        Given a set of items, each with a weight and value, determine which items to include in a 
        knapsack so that the total weight is less than or equal to a given capacity and the total 
        value is maximized.
        
        **Why Greedy Fails:**
        - Greedy selects items based on value/weight ratio
        - It cannot reconsider previous choices
        - May miss better combinations of items
        
        **Why DP Works:**
        - Considers all possible combinations
        - Uses optimal substructure property
        - Guarantees the optimal solution
        
        ### 🎯 Learning Objectives
        1. Understand the difference between greedy and optimal algorithms
        2. Learn dynamic programming approach for optimization problems
        3. Analyze time and space complexity trade-offs
        """)


if __name__ == "__main__":
    main()

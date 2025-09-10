import streamlit as st
import math

def generate_arithmetic_sequence(first_term, common_diff, num_terms):
    """Generate arithmetic sequence terms"""
    sequence = []
    for i in range(num_terms):
        term = first_term + i * common_diff
        sequence.append(term)
    return sequence

def calculate_arithmetic_sum(first_term, common_diff, num_terms):
    """Calculate sum of arithmetic sequence using formula: n/2 * (2a + (n-1)d)"""
    return (num_terms / 2) * (2 * first_term + (num_terms - 1) * common_diff)

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """Generate geometric sequence terms"""
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_sum(first_term, common_ratio, num_terms):
    """Calculate sum of geometric sequence"""
    if common_ratio == 1:
        return first_term * num_terms
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def validate_inputs(first_term, second_param, num_terms, sequence_type):
    """Validate user inputs"""
    errors = []
    
    if first_term is None:
        errors.append("First term is required")
    
    if second_param is None:
        if sequence_type == "arithmetic":
            errors.append("Common difference is required")
        else:
            errors.append("Common ratio is required")
    
    if num_terms is None:
        errors.append("Number of terms is required")
    elif num_terms <= 0:
        errors.append("Number of terms must be positive")
    elif num_terms > 1000:
        errors.append("Number of terms cannot exceed 1000")
    
    if sequence_type == "geometric" and second_param == 0:
        errors.append("Common ratio cannot be zero")
    
    return errors

def main():
    st.title("🔢 Arithmetic & Geometric Sequence Generator")
    st.markdown("Generate sequences and calculate their sums with ease!")
    
    # Create tabs for different sequence types
    tab1, tab2 = st.tabs(["📈 Arithmetic Sequence", "📊 Geometric Sequence"])
    
    with tab1:
        st.header("Arithmetic Sequence")
        st.markdown("An arithmetic sequence is a sequence where each term increases by a constant difference.")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            arith_first = st.number_input(
                "First Term (a₁)", 
                value=1.0, 
                step=1.0,
                key="arith_first",
                help="The first term of the arithmetic sequence"
            )
        
        with col2:
            arith_diff = st.number_input(
                "Common Difference (d)", 
                value=1.0, 
                step=1.0,
                key="arith_diff",
                help="The constant difference between consecutive terms"
            )
        
        with col3:
            arith_terms = st.number_input(
                "Number of Terms (n)", 
                min_value=1, 
                max_value=1000, 
                value=10,
                step=1,
                key="arith_terms",
                help="How many terms to generate"
            )
        
        if st.button("Generate Arithmetic Sequence", key="arith_button"):
            errors = validate_inputs(arith_first, arith_diff, arith_terms, "arithmetic")
            
            if errors:
                for error in errors:
                    st.error(error)
            else:
                # Generate sequence
                sequence = generate_arithmetic_sequence(arith_first, arith_diff, arith_terms)
                arith_sum = calculate_arithmetic_sum(arith_first, arith_diff, arith_terms)
                
                st.success("✅ Arithmetic sequence generated successfully!")
                
                # Display sequence information
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Sequence Terms")
                    # Display terms in a nice format
                    terms_text = ", ".join([f"{term:g}" for term in sequence])
                    st.text_area(
                        "Terms:", 
                        value=terms_text, 
                        height=100,
                        disabled=True
                    )
                
                with col2:
                    st.subheader("Sequence Information")
                    st.metric("Sum of Terms", f"{arith_sum:g}")
                    st.metric("First Term", f"{arith_first:g}")
                    st.metric("Common Difference", f"{arith_diff:g}")
                    st.metric("Number of Terms", arith_terms)
                
                # Display formula
                st.subheader("Formula Used")
                st.latex(r"a_n = a_1 + (n-1) \cdot d")
                st.latex(r"S_n = \frac{n}{2}[2a_1 + (n-1)d]")
    
    with tab2:
        st.header("Geometric Sequence")
        st.markdown("A geometric sequence is a sequence where each term is multiplied by a constant ratio.")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            geom_first = st.number_input(
                "First Term (a₁)", 
                value=1.0, 
                step=1.0,
                key="geom_first",
                help="The first term of the geometric sequence"
            )
        
        with col2:
            geom_ratio = st.number_input(
                "Common Ratio (r)", 
                value=2.0, 
                step=0.1,
                key="geom_ratio",
                help="The constant ratio between consecutive terms"
            )
        
        with col3:
            geom_terms = st.number_input(
                "Number of Terms (n)", 
                min_value=1, 
                max_value=100, 
                value=10,
                step=1,
                key="geom_terms",
                help="How many terms to generate (limited to 100 for geometric sequences)"
            )
        
        if st.button("Generate Geometric Sequence", key="geom_button"):
            errors = validate_inputs(geom_first, geom_ratio, geom_terms, "geometric")
            
            if errors:
                for error in errors:
                    st.error(error)
            else:
                # Check for potential overflow
                try:
                    # Test if the sequence will produce reasonable values
                    test_term = geom_first * (geom_ratio ** (geom_terms - 1))
                    if abs(test_term) > 1e15:
                        st.warning("⚠️ Warning: Large values detected. Results may be very large numbers.")
                    
                    # Generate sequence
                    sequence = generate_geometric_sequence(geom_first, geom_ratio, geom_terms)
                    geom_sum = calculate_geometric_sum(geom_first, geom_ratio, geom_terms)
                    
                    st.success("✅ Geometric sequence generated successfully!")
                    
                    # Display sequence information
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Sequence Terms")
                        # Format terms nicely, handling large numbers
                        formatted_terms = []
                        for term in sequence:
                            if abs(term) > 1e6:
                                formatted_terms.append(f"{term:.2e}")
                            else:
                                formatted_terms.append(f"{term:g}")
                        
                        terms_text = ", ".join(formatted_terms)
                        st.text_area(
                            "Terms:", 
                            value=terms_text, 
                            height=150,
                            disabled=True
                        )
                    
                    with col2:
                        st.subheader("Sequence Information")
                        # Format sum nicely
                        if abs(geom_sum) > 1e6:
                            st.metric("Sum of Terms", f"{geom_sum:.2e}")
                        else:
                            st.metric("Sum of Terms", f"{geom_sum:g}")
                        
                        st.metric("First Term", f"{geom_first:g}")
                        st.metric("Common Ratio", f"{geom_ratio:g}")
                        st.metric("Number of Terms", geom_terms)
                    
                    # Display formula
                    st.subheader("Formula Used")
                    st.latex(r"a_n = a_1 \cdot r^{n-1}")
                    if geom_ratio == 1:
                        st.latex(r"S_n = n \cdot a_1 \quad \text{(when r = 1)}")
                    else:
                        st.latex(r"S_n = a_1 \cdot \frac{1-r^n}{1-r} \quad \text{(when r ≠ 1)}")
                
                except OverflowError:
                    st.error("❌ Error: Numbers are too large to calculate. Please use smaller values.")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    # Add information section
    with st.expander("ℹ️ About Sequences"):
        st.markdown("""
        ### Arithmetic Sequences
        - **Definition**: A sequence where the difference between consecutive terms is constant
        - **Formula**: aₙ = a₁ + (n-1)d
        - **Sum Formula**: Sₙ = n/2[2a₁ + (n-1)d]
        - **Example**: 2, 5, 8, 11, 14... (first term = 2, common difference = 3)
        
        ### Geometric Sequences
        - **Definition**: A sequence where each term is found by multiplying the previous term by a constant
        - **Formula**: aₙ = a₁ × r^(n-1)
        - **Sum Formula**: Sₙ = a₁ × (1-rⁿ)/(1-r) when r ≠ 1, or Sₙ = n × a₁ when r = 1
        - **Example**: 3, 6, 12, 24, 48... (first term = 3, common ratio = 2)
        """)

if __name__ == "__main__":
    main()

import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Título y descripción en inglés
st.title("Interactive Derivative Calculator 🧮")
st.write("Enter a polynomial to see its derivative, step-by-step explanation, and graph.")

# Entrada del usuario
expression_input = st.text_input("Enter your function (use 'x' as the variable):", "x**2 + 3*x")

if expression_input:
    x = sp.symbols('x')
    try:
        # Convertir texto a expresión matemática
        f = sp.sympify(expression_input)
        f_prime = sp.diff(f, x)

        # 1. RESULTADO (Result)
        st.subheader("1. Result")
        st.latex(f"f(x) = {sp.latex(f)}")
        st.latex(f"f'(x) = {sp.latex(f_prime)}")

        # 2. EXPLICACIÓN (Explanation)
        st.subheader("2. Explanation")
        st.write(f"To differentiate the function **{expression_input}**, we apply the power rule differentiation rules:")
        
        # Caja azul con la regla
        st.info(r"General Power Rule: The derivative of $x^n$ is $n \cdot x^{n-1}$")

        # 3. GRÁFICA (Graph)
        st.subheader("3. Graph")
        
        # Crear datos para la gráfica
        f_lambdified = sp.lambdify(x, f, "numpy")
        f_prime_lambdified = sp.lambdify(x, f_prime, "numpy")
        
        # Rango del eje X
        x_vals = np.linspace(-10, 10, 400)
        
        # Calcular valores Y, manejando constantes
        try:
            y_vals = f_lambdified(x_vals)
            # Si el resultado es un número simple (constante), crear un array del mismo tamaño
            if np.isscalar(y_vals):
                y_vals = np.full_like(x_vals, y_vals)
        except:
            y_vals = np.full_like(x_vals, float(f))

        try:
            y_prime_vals = f_prime_lambdified(x_vals)
            if np.isscalar(y_prime_vals):
                y_prime_vals = np.full_like(x_vals, y_prime_vals)
        except:
            y_prime_vals = np.full_like(x_vals, float(f_prime))

        # Dibujar la gráfica
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(x_vals, y_vals, label='f(x) (Function)', color='blue')
        ax.plot(x_vals, y_prime_vals, label="f'(x) (Derivative)", color='red', linestyle='--')
        
        ax.axhline(0, color='black', linewidth=0.5)
        ax.axvline(0, color='black', linewidth=0.5)
        ax.set_ylim(-20, 20) # Limitar vista vertical para que se vea bien
        ax.grid(True, linestyle=':', alpha=0.6)
        ax.legend()
        
        st.pyplot(fig)

    except Exception as e:
        st.error(f"Error: Could not parse function. Please check your syntax (e.g., use x**2 for x squared). Details: {e}")
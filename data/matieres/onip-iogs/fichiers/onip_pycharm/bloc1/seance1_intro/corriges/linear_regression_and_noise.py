import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression


def plot_linear_regression_with_noise(
    x,
    y,
    noise_level,
    ax
):
    """
    Ajoute du bruit aux données, effectue une régression
    linéaire et affiche les résultats.

    Parameters
    ----------
    x : numpy.ndarray
        Données de la variable indépendante.
    y : numpy.ndarray
        Données idéales de la variable dépendante.
    noise_level : float
        Écart-type du bruit ajouté.
    ax : matplotlib.axes.Axes
        Axe sur lequel réaliser le graphique.
    """

    # Génération du bruit
    noise = np.random.normal(
        0,
        noise_level,
        y.shape
    )

    # Données bruitées
    y_noisy = y + noise

    # Mise en forme de x pour Scikit-learn
    x_reshaped = x.reshape(-1, 1)

    # Création et entraînement du modèle
    model = LinearRegression()
    model.fit(x_reshaped, y_noisy)

    # Prédiction avec le modèle
    y_predicted = model.predict(x_reshaped)

    # Coefficients de la droite
    slope = model.coef_[0]
    intercept = model.intercept_

    # Affichage des données bruitées
    ax.scatter(
        x,
        y_noisy,
        label=f"Bruit = {noise_level}"
    )

    # Affichage de la régression
    ax.plot(
        x,
        y_predicted,
        linewidth=2,
        label="Régression"
    )

    # Équation
    equation_text = (
        f"y = {slope:.2f}x + {intercept:.2f}"
    )

    ax.text(
        0.05,
        0.95,
        equation_text,
        transform=ax.transAxes,
        verticalalignment="top"
    )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title(f"Bruit = {noise_level}")
    ax.legend()
    ax.grid()


# Reproductibilité
np.random.seed(0)

# Données idéales
x = np.linspace(0, 10, 20)
y = 2.5 * x - 4.2

# Six niveaux de bruit
noise_levels = [0.5, 1, 2, 3, 5, 7]

# Création d'une figure contenant 6 sous-figures
fig, axes = plt.subplots(
    2,
    3,
    figsize=(12, 7)
)

# Transformation de la matrice d'axes en tableau 1D
axes = axes.ravel()

# Création des six graphiques
for ax, noise_level in zip(axes, noise_levels):
    plot_linear_regression_with_noise(
        x,
        y,
        noise_level,
        ax
    )

# Ajustement automatique
plt.tight_layout()

# Affichage
plt.show()
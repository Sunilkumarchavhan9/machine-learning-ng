import numpy as np
import matplotlib.pyplot as plt

__all__ = [
    "plt_import",
    "plt_intuition",
    "plt_stationary",
    "plt_update_onclick",
    "soup_bowl",
    "plt_house_x",
    "plt_contour_wgrad",
    "plt_divergence",
    "plt_gradients",
]


def plt_import():
    """Minimal helper: returns matplotlib and numpy for convenience."""
    return plt, np


def plt_intuition(x=None, y=None):
    """Create a simple illustrative plot and return (fig, ax).

    If `x` and `y` are provided (array-like), scatter them on the plot.
    """
    fig, ax = plt.subplots()
    xx = np.linspace(-2, 2, 200)
    ax.plot(xx, xx**3, label="cubic")
    if x is not None and y is not None:
        try:
            ax.scatter(x, y, color="tab:orange", label="data")
        except Exception:
            pass
    ax.set_title("Intuition")
    ax.legend()
    return fig, ax


def plt_stationary(*args, **kwargs):
    """Create a stationary (static) example plot and return (fig, ax, dyn_items).

    Supports calling as `plt_stationary()` or `plt_stationary(x, y)`.
    Returns `(fig, ax, dyn_items)` where `dyn_items` may be empty.
    """
    # Extract x,y from positional or keyword args
    x = None
    y = None
    if len(args) >= 2:
        x, y = args[0], args[1]
    else:
        x = kwargs.get("x", None)
        y = kwargs.get("y", None)

    fig, ax = plt.subplots()
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(t, np.sin(t), label="sin")
    dyn_items = {}
    if x is not None and y is not None:
        try:
            sc = ax.scatter(x, y, color="tab:orange", label="data")
            dyn_items["scatter"] = sc
        except Exception:
            pass
    ax.set_title("Stationary")
    ax.legend()
    return fig, ax, dyn_items


def plt_update_onclick(*args, callback=None):
    """Create an onclick updater.

    Usage patterns supported:
    - `plt_update_onclick(callback)` (previous API): returns an onclick that
      calls `callback(event)`.
    - `plt_update_onclick(fig, ax, x, y, dyn_items)`: returns a no-op updater
      compatible with notebooks that expect an updater object. Implementations
      can customize behavior by providing `callback=` as keyword.
    """
    # Case: single callable argument (legacy API)
    if len(args) == 1 and callable(args[0]) and callback is None:
        cb = args[0]
        def _on_click(event):
            try:
                cb(event)
            except Exception:
                pass
        return _on_click

    # Case: fig, ax, x, y, dyn_items
    if len(args) >= 5:
        fig, ax, x, y, dyn_items = args[:5]
        def _on_click(event):
            # Default behavior: no-op. Keep for compatibility.
            return None
        return _on_click

    # Fallback no-op
    def _noop(event):
        return None
    return _noop


def soup_bowl():
    """Create a decorative 'soup bowl' plot used in some course notebooks."""
    fig, ax = plt.subplots()
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1 + 0.3 * np.sin(8 * t)
    x = r * np.cos(t)
    y = r * np.sin(t)
    ax.plot(x, y, color="tab:blue")
    ax.set_aspect('equal')
    ax.set_title("Soup Bowl")
    return fig, ax


def plt_house_x(X, y):
    """Plot house data"""
    plt.scatter(X, y, marker='x', c='r')
    plt.ylabel('Price (in 1000s of dollars)')
    plt.xlabel('Size (1000 sqft)')


def plt_contour_wgrad(x, y, p_hist, ax, w_range=None, b_range=None, contours=None, resolution=None):
    """Plot contour with gradient path"""
    from matplotlib import cm
    
    if w_range is None:
        w_range = [min([p[0] for p in p_hist]) - 5, max([p[0] for p in p_hist]) + 5, 0.5]
    if b_range is None:
        b_range = [min([p[1] for p in p_hist]) - 5, max([p[1] for p in p_hist]) + 5, 0.5]
    
    w = np.arange(w_range[0], w_range[1], w_range[2])
    b = np.arange(b_range[0], b_range[1], b_range[2])
    W, B = np.meshgrid(w, b)
    Z = np.zeros_like(W)
    
    # This requires compute_cost to be passed or available
    try:
        for i in range(W.shape[0]):
            for j in range(W.shape[1]):
                # Placeholder - user should pass compute_cost function if needed
                pass
    except:
        pass
    
    ax.contour(W, B, Z, levels=contours or 10)
    
    # Plot gradient path
    w_path = [p[0] for p in p_hist]
    b_path = [p[1] for p in p_hist]
    ax.plot(w_path, b_path, 'r.-', markersize=5)
    ax.set_xlabel('w')
    ax.set_ylabel('b')
    ax.set_title('Contour plot with gradient descent path')


def plt_divergence(p_hist, J_hist, x, y):
    """Plot divergence visualization"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Left plot: w progression
    w_vals = [p[0] for p in p_hist]
    ax1.plot(w_vals[:min(20, len(w_vals))], 'b.-', markersize=5)
    ax1.set_title("w progression (divergence)")
    ax1.set_ylabel('w')
    ax1.set_xlabel('iteration')
    
    # Right plot: cost progression
    ax2.plot(J_hist, 'r.-', markersize=5)
    ax2.set_title("Cost progression (divergence)")
    ax2.set_ylabel('Cost')
    ax2.set_xlabel('iteration')
    
    return fig, ax1, ax2


def plt_gradients(x, y, compute_cost, compute_gradient):
    """Plot gradients visualization"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Left plot: gradient vs w (with fixed b)
    b_fixed = 100
    w_range = np.linspace(-50, 200, 100)
    dj_dw_vals = []
    
    for w in w_range:
        dj_dw, _ = compute_gradient(x, y, w, b_fixed)
        dj_dw_vals.append(dj_dw)
    
    ax1.plot(w_range, dj_dw_vals)
    ax1.set_title(f'Gradient dJ/dw (b={b_fixed})')
    ax1.set_ylabel('dJ/dw')
    ax1.set_xlabel('w')
    ax1.grid()
    
    # Right plot: quiver plot of gradients
    w_range2 = np.linspace(-50, 200, 10)
    b_range2 = np.linspace(50, 150, 10)
    
    for w in w_range2:
        for b in b_range2:
            dj_dw, dj_db = compute_gradient(x, y, w, b)
            ax2.quiver(w, b, -dj_dw, -dj_db, alpha=0.5)
    
    ax2.set_title('Gradient vectors')
    ax2.set_xlabel('w')
    ax2.set_ylabel('b')
    ax2.grid()
    
    return fig, ax1, ax2

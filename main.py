from medical_data_visualizer import draw_cat_plot, draw_heat_map
import test_module  # imports the tests

# Optional: draw plots
cat_fig = draw_cat_plot()
heat_fig = draw_heat_map()

# Show the plots
import matplotlib.pyplot as plt
plt.show()

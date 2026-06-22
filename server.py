from fastmcp import FastMCP
from prefab_ui.app import PrefabApp
from prefab_ui.rx import Rx
from prefab_ui.actions import SetState
from prefab_ui.components import Column, Row, Button, Card, H3, If
from prefab_ui.components.charts import BarChart, PieChart, ChartSeries

mcp = FastMCP("Data Sharing App")

# 1. Define your data ONCE
SHARED_DATA = [
    {"department": "Engineering", "budget": 120000},
    {"department": "Marketing", "budget": 85000},
    {"department": "Sales", "budget": 105000},
    {"department": "HR", "budget": 45000},
]

@mcp.tool(app=True)
def budget_dashboard() -> PrefabApp:
    
    with PrefabApp(state={"active_tab": "tab_1"}) as app:
        with Column(gap=6, css_class="p-6"):
            H3("Department Budget Overview")
            
            # --- TAB NAVIGATION BUTTONS ---
            with Row(gap=4):
                Button("📊 Bar Chart View", on_click=SetState("active_tab", "tab_1"), variant="outline")
                Button("🥧 Pie Chart View", on_click=SetState("active_tab", "tab_2"), variant="outline")
            
            # --- TAB 1: Bar Chart ---
            with If(Rx("active_tab == 'tab_1'")):
                with Card(css_class="p-5 border-blue-200"):
                    H3("Budget by Department (Bar)")
                    BarChart(
                        data=SHARED_DATA, # <--- Passing the data here
                        x_axis="department",
                        series=[ChartSeries(data_key="budget", label="Budget ($)", color="#0284c7")]
                    )

            # --- TAB 2: Pie Chart ---
            with If(Rx("active_tab == 'tab_2'")):
                with Card(css_class="p-5 border-emerald-200"):
                    H3("Budget Distribution (Pie)")
                    PieChart(
                        data=SHARED_DATA, # <--- Passing the EXACT SAME data here!
                        data_key="budget",
                        name_key="department",
                        inner_radius=45
                    )
                    
    return app
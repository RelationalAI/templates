"""Train the deployed demand-forecasting GNN and register its version.

Run after `rai models deploy --path model`:
    python train.py

`gnn.fit()` deploys the model if it changed and trains over the train and
validation tables the deployment installed. `gnn.register_model()` then
registers the run as the model and version that
`reasoners.predictive.gnns.demand_forecast` names in raiconfig.yaml.
"""

from model import gnn, model


def main() -> None:
    print("=" * 60)
    print("Predictive: demand-forecasting regression GNN")
    print("=" * 60)
    gnn.fit()
    registered = model.config.reasoners.predictive.gnns["demand_forecast"]
    database, schema = registered.registry.split(".")
    gnn.register_model(
        model_database=database,
        model_schema=schema,
        model_name=registered.model,
        version_name=registered.version,
    )
    print(f"Registered {registered.model} version {registered.version} in {registered.registry}.")


if __name__ == "__main__":
    main()

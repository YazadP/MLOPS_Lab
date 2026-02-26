from azure.ai.ml.entities import Environment
from connect_azure import ml_client

env = Environment(
    name="mlops-env",
    description="Reproducible ML environment",
    conda_file="environments/conda.yml",
    image="mcr.microsoft.com/azureml/openmpi4.1.0-ubuntu20.04"
)

ml_client.environments.create_or_update(env)

print("Environment registered in Azure ML!")
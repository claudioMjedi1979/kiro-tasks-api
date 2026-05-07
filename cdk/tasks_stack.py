from aws_cdk import (
    Stack,
    Duration,
    RemovalPolicy,
    CfnOutput,
    aws_dynamodb as dynamodb,
    aws_lambda as lambda_,
    aws_apigateway as apigw,
)
from constructs import Construct


class TasksApiStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # ── DynamoDB Table ────────────────────────────────────────────────────
        table = dynamodb.Table(
            self, "TasksTable",
            table_name="Tasks",
            partition_key=dynamodb.Attribute(
                name="id",
                type=dynamodb.AttributeType.STRING,
            ),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST,
            removal_policy=RemovalPolicy.DESTROY,  # Altere para RETAIN em produção
        )

        # ── Lambda Function ───────────────────────────────────────────────────
        handler = lambda_.Function(
            self, "TasksHandler",
            function_name="kiro-tasks-handler",
            runtime=lambda_.Runtime.PYTHON_3_12,
            code=lambda_.Code.from_asset("../lambda"),
            handler="handler.lambda_handler",
            timeout=Duration.seconds(10),
            memory_size=256,
            environment={
                "TABLE_NAME": table.table_name,
            },
        )

        # Permissões mínimas necessárias
        table.grant(handler,
            "dynamodb:PutItem",
            "dynamodb:Scan",
            "dynamodb:GetItem",
            "dynamodb:DeleteItem",
        )

        # ── API Gateway ───────────────────────────────────────────────────────
        api = apigw.RestApi(
            self, "TasksApi",
            rest_api_name="kiro-tasks-api",
            description="API de tarefas — demo Kiro spec-driven development",
            default_cors_preflight_options=apigw.CorsOptions(
                allow_origins=apigw.Cors.ALL_ORIGINS,
                allow_methods=apigw.Cors.ALL_METHODS,
            ),
            deploy_options=apigw.StageOptions(stage_name="prod"),
        )

        lambda_integration = apigw.LambdaIntegration(handler)

        # /tasks
        tasks_resource = api.root.add_resource("tasks")
        tasks_resource.add_method("POST", lambda_integration)
        tasks_resource.add_method("GET", lambda_integration)

        # /tasks/{id}
        task_id_resource = tasks_resource.add_resource("{id}")
        task_id_resource.add_method("DELETE", lambda_integration)

        # ── Outputs ───────────────────────────────────────────────────────────
        CfnOutput(self, "ApiUrl",
            value=api.url,
            description="URL base da API",
            export_name="TasksApiUrl",
        )

        CfnOutput(self, "TableName",
            value=table.table_name,
            description="Nome da tabela DynamoDB",
        )

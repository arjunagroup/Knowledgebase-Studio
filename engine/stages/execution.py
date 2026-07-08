def execute(self, context: BuildContext) -> None:
    ...
    publishers = [
        publisher.__class__.__name__
        for publisher in context.publisher_registry
    ]

    manifest = BuildManifest(
        context.project.output,
    )

    manifest.write(
        result=context.build_result,
        publishers=publishers,
    )
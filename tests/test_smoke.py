def test_import_everything():
    import automl_meta
    import automl_meta.data_benchmark
    import automl_meta.evaluation
    import automl_meta.meta_features
    import automl_meta.meta_model
    import automl_meta.optimizer

    assert automl_meta.__version__

import pytest
from my_project.main import main
from unittest.mock import patch
@patch('my_project.main.get_engine')
@patch('my_project.main.fetch_data')
@patch('my_project.main.export_to_excel')
@patch('my_project.main.Settings')
def test_main_calls_layers_in_order(Settings, export_to_excel, mock_fetch, mock_engine):
    main()
    mock_fetch.assert_called_once()
    mock_engine.assert_called_once_with(Settings.return_value.database_url)
    export_to_excel.assert_called_once()
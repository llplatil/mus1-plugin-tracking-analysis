from __future__ import annotations

from datetime import datetime
from typing import Dict, Any, List

from mus1.plugins.base_plugin import BasePlugin
from mus1.core.metadata import PluginMetadata, ExperimentMetadata, ProjectState


class Mus1TrackingAnalysis(BasePlugin):
    def plugin_self_metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="Mus1TrackingAnalysis",
            date_created=datetime.now(),
            version="0.1.0",
            description="Calculates basic kinematic metrics for experiments with tracking data.",
            author="MUS1 Team",
            readable_data_formats=[],
            analysis_capabilities=["distance_speed", "zone_time"],
            plugin_type="analysis",
            supported_experiment_types=["OpenField", "NovelObject", "EZM"],
        )

    def readable_data_formats(self) -> List[str]:
        return []

    def analysis_capabilities(self) -> List[str]:
        return ["distance_speed", "zone_time"]

    def validate_experiment(self, experiment: ExperimentMetadata, project_state: ProjectState) -> None:
        return None

    def analyze_experiment(self, experiment: ExperimentMetadata, data_manager, capability: str) -> Dict[str, Any]:
        return {"status": "failed", "error": "Not implemented in scaffold", "capability_executed": capability}



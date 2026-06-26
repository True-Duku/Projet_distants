from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
from enum import Enum


class ProjectStatus(str, Enum):
    """Project status enumeration."""
    OPERATING = "Operating"
    PROPOSED = "Proposed"
    UNDER_CONSTRUCTION = "Under Construction"
    DELAYED = "Delayed"
    BLOCKED = "Blocked"


class DataCenterProjectType(str, Enum):
    """Data center type enumeration."""
    HYPERSCALER = "Hyperscaler"
    MEGA_CAMPUS = "Mega Campus"


class EnergySource(str, Enum):
    """Energy source enumeration."""
    NUCLEAR = "Nuclear"
    FOSSIL_FUEL = "Fossil fuel"
    GAS = "Gas"
    RENEWABLE = "Renewable"
    MIXED = "Mixed"


class DataCenterProject(BaseModel):
    # -----------------------
    # OVERVIEW
    # -----------------------
    name: str = Field(
        default=None,
        description="Name of the data center.",
    )
    address: Optional[str] = Field(
        default=None,
        description="Street address.",
    )
    city: Optional[str] = Field(
        default=None,
        description="City.",
    )
    state: Optional[str] = Field(
        default=None,
        description="State.",
    )
    country: Optional[str] = Field(
        default=None,
        description="Country.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Qualitative information of the project, context description, number of phases, specificities of the project.",
    )
    operator: Optional[str] = Field(
        default=None,
        description="Operator name.",
    )
    project_cost: Optional[float] = Field(
        default=None,
        description="Project cost in millions USD.",
    )
    status: Optional[ProjectStatus] = Field(
        default=None,
        description="Project status (Operating, Proposed, Under Construction, Delayed, Blocked).",
    )

    # -----------------------
    # INFRASTRUCTURE
    # -----------------------
    total_power_mw: Optional[float] = Field(
        default=None,
        description="Total power delivered to the facility (for IT and the whole infrastructure) in MW.",
    )
    dc_type: Optional[DataCenterProjectType] = Field(
        default=None,
        description="Type of data center (Hyperscaler, Mega Campus).",
    )
    power_source: Optional[str] = Field(
        default=None,
        description="Origin of energy (Nuclear, Fossil fuel, Gas, etc.).",
    )
    it_rooms_floor_area_sqm: Optional[float] = Field(
        default=None,
        description="Part of the facility dedicated to IT equipment (servers, storage, etc.) in square meters.",
    )
    total_floor_area_sqm: Optional[float] = Field(
        default=None,
        description="Total floor area in square meters.",
    )
    number_of_buildings: Optional[int] = Field(
        default=None,
        description="Number of buildings.",
    )
    building_footprint_sqm: Optional[float] = Field(
        default=None,
        description="Building footprint in square meters.",
    )
    operator_pue: Optional[float] = Field(
        default=None,
        description="Operator Power Usage Effectiveness (PUE).",
    )
    operator_wue: Optional[float] = Field(
        default=None,
        description="Operator Water Usage Effectiveness (WUE).",
    )
    operator_cue: Optional[float] = Field(
        default=None,
        description="Operator Carbon Usage Effectiveness (CUE).",
    )
    cooling_source: Optional[str] = Field(
        default=None,
        description="Cooling source.",
    )
    minimum_fossil_fuel_stored_l: Optional[float] = Field(
        default=None,
        description="Minimum fossil fuel stored in liters.",
    )
    generator_capacity: Optional[str] = Field(
        default=None,
        description="Generator capacity.",
    )
    generator_liquid: Optional[str] = Field(
        default=None,
        description="Generator liquid type.",
    )
    land_footprint_sqm: Optional[float] = Field(
        default=None,
        description="Land footprint in square meters.",
    )

    # -----------------------
    # POWER / PROJECT
    # -----------------------
    ai_or_cloud_actor: Optional[str] = Field(
        default=None,
        description="Primary AI or cloud actor.",
    )
    direct_jobs_created: Optional[int] = Field(
        default=None,
        description="Number of direct jobs created.",
    )
    investor_companies: Optional[str] = Field(
        default=None,
        description="Investor companies.",
    )
    construction_contractor_operator: Optional[str] = Field(
        default=None,
        description="Construction contractor / operator.",
    )
    tenant: Optional[str] = Field(
        default=None,
        description="Tenant.",
    )
    capex: Optional[str] = Field(
        default=None,
        description="Capital expenditure (CAPEX).",
    )
    compute_cost: Optional[str] = Field(
        default=None,
        description="Compute cost.",
    )
    indirect_jobs: Optional[int] = Field(
        default=None,
        description="Number of indirect jobs.",
    )
    construction_jobs: Optional[int] = Field(
        default=None,
        description="Number of construction jobs.",
    )
    jobs_announced_by_operator: Optional[int] = Field(
        default=None,
        description="Number of jobs announced by the operator.",
    )

    # -----------------------
    # SOURCE
    # -----------------------
    article_url: Optional[HttpUrl] = Field(
        default=None,
        description="Article URL.",
    )
    article_summary: Optional[str] = Field(
        default=None,
        description="Article summary.",
    )
    article_date: Optional[str] = Field(
        default=None,
        description="Article date.",
    )
    article_title: Optional[str] = Field(
        default=None,
        description="Article title.",
    )

    class Config:
        """Pydantic model configuration."""
        str_strip_whitespace = True
        json_encoders = {
            HttpUrl: lambda v: str(v) if v else None,
        }
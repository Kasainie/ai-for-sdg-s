import { NextResponse } from "next/server"

export async function POST(request: Request) {
  try {
    const data = await request.json()

    // Extract features
    const gdp = Number.parseFloat(data.gdp) || 0
    const population = Number.parseFloat(data.population) || 0
    const energyConsumption = Number.parseFloat(data.energyConsumption) || 0
    const renewableEnergy = Number.parseFloat(data.renewableEnergy) || 0
    const industrialization = Number.parseFloat(data.industrialization) || 0

    // Simplified prediction model based on the Random Forest logic
    // This mimics the trained model's behavior for demo purposes
    const baseEmission = energyConsumption * 0.4 + population * 2.5
    const gdpFactor = (gdp / 10000) * 15
    const renewableFactor = -(renewableEnergy * 0.8)
    const industrialFactor = (industrialization / 100) * 50

    // Calculate prediction
    let prediction = baseEmission + gdpFactor + renewableFactor + industrialFactor

    // Add some realistic variance
    prediction = Math.max(50, prediction + (Math.random() * 20 - 10))

    return NextResponse.json({
      prediction,
      features: {
        gdp,
        population,
        energyConsumption,
        renewableEnergy,
        industrialization,
      },
    })
  } catch (error) {
    console.error("Prediction error:", error)
    return NextResponse.json({ error: "Failed to make prediction" }, { status: 500 })
  }
}

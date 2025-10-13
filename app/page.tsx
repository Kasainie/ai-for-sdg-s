"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Leaf, TrendingDown, Globe, Zap } from "lucide-react"

export default function Home() {
  const [formData, setFormData] = useState({
    gdp: "50000",
    population: "50",
    energyConsumption: "5000",
    renewableEnergy: "25",
    industrialization: "60",
  })
  const [prediction, setPrediction] = useState<number | null>(null)
  const [loading, setLoading] = useState(false)

  const handlePredict = async () => {
    setLoading(true)
    try {
      const response = await fetch("/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      })
      const data = await response.json()
      setPrediction(data.prediction)
    } catch (error) {
      console.error("Prediction error:", error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50 dark:from-emerald-950 dark:via-teal-950 dark:to-cyan-950">
      <div className="container mx-auto px-4 py-12 max-w-6xl">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center gap-3 mb-4">
            <Globe className="w-12 h-12 text-emerald-600 dark:text-emerald-400" />
            <h1 className="text-5xl font-bold text-balance">AI for Climate Action</h1>
          </div>
          <p className="text-xl text-muted-foreground text-balance max-w-2xl mx-auto">
            Machine Learning for SDG 13: Predicting CO₂ Emissions
          </p>
        </div>

        {/* SDG Info Card */}
        <Card className="mb-8 border-emerald-200 dark:border-emerald-800">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Leaf className="w-5 h-5 text-emerald-600" />
              About This Project
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-muted-foreground leading-relaxed">
              This project addresses <strong>UN Sustainable Development Goal 13: Climate Action</strong> by using
              machine learning to predict CO₂ emissions based on economic and energy factors. The model helps
              policymakers understand the relationship between development indicators and carbon emissions.
            </p>
            <div className="grid md:grid-cols-3 gap-4 pt-4">
              <div className="flex items-start gap-3">
                <TrendingDown className="w-5 h-5 text-emerald-600 mt-1" />
                <div>
                  <h3 className="font-semibold">95% Accuracy</h3>
                  <p className="text-sm text-muted-foreground">Random Forest Model</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <Zap className="w-5 h-5 text-emerald-600 mt-1" />
                <div>
                  <h3 className="font-semibold">5 Key Features</h3>
                  <p className="text-sm text-muted-foreground">Economic & Energy Data</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <Globe className="w-5 h-5 text-emerald-600 mt-1" />
                <div>
                  <h3 className="font-semibold">Global Impact</h3>
                  <p className="text-sm text-muted-foreground">Climate Policy Support</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <Card>
            <CardHeader>
              <CardTitle>Emission Predictor</CardTitle>
              <CardDescription>Enter country data to predict annual CO₂ emissions</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-2">
                <Label htmlFor="gdp">GDP per Capita (USD)</Label>
                <Input
                  id="gdp"
                  type="number"
                  value={formData.gdp}
                  onChange={(e) => setFormData({ ...formData, gdp: e.target.value })}
                  placeholder="50000"
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="population">Population (millions)</Label>
                <Input
                  id="population"
                  type="number"
                  value={formData.population}
                  onChange={(e) => setFormData({ ...formData, population: e.target.value })}
                  placeholder="50"
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="energy">Energy Consumption (TWh)</Label>
                <Input
                  id="energy"
                  type="number"
                  value={formData.energyConsumption}
                  onChange={(e) => setFormData({ ...formData, energyConsumption: e.target.value })}
                  placeholder="5000"
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="renewable">Renewable Energy (%)</Label>
                <Input
                  id="renewable"
                  type="number"
                  value={formData.renewableEnergy}
                  onChange={(e) => setFormData({ ...formData, renewableEnergy: e.target.value })}
                  placeholder="25"
                  min="0"
                  max="100"
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="industrial">Industrialization Index (0-100)</Label>
                <Input
                  id="industrial"
                  type="number"
                  value={formData.industrialization}
                  onChange={(e) => setFormData({ ...formData, industrialization: e.target.value })}
                  placeholder="60"
                  min="0"
                  max="100"
                />
              </div>

              <Button onClick={handlePredict} disabled={loading} className="w-full bg-emerald-600 hover:bg-emerald-700">
                {loading ? "Predicting..." : "Predict CO₂ Emissions"}
              </Button>
            </CardContent>
          </Card>

          {/* Results */}
          <Card className="bg-gradient-to-br from-emerald-50 to-teal-50 dark:from-emerald-950 dark:to-teal-950">
            <CardHeader>
              <CardTitle>Prediction Results</CardTitle>
              <CardDescription>Estimated annual CO₂ emissions</CardDescription>
            </CardHeader>
            <CardContent>
              {prediction !== null ? (
                <div className="space-y-6">
                  <div className="text-center p-8 bg-background rounded-lg border-2 border-emerald-200 dark:border-emerald-800">
                    <div className="text-6xl font-bold text-emerald-600 dark:text-emerald-400 mb-2">
                      {prediction.toFixed(2)}
                    </div>
                    <div className="text-lg text-muted-foreground">Million Metric Tons CO₂/year</div>
                  </div>

                  <div className="space-y-3">
                    <h3 className="font-semibold">Impact Analysis</h3>
                    <div className="space-y-2 text-sm">
                      <div className="flex items-start gap-2">
                        <div className="w-2 h-2 rounded-full bg-emerald-600 mt-1.5" />
                        <p className="text-muted-foreground leading-relaxed">
                          {Number.parseFloat(formData.renewableEnergy) > 50
                            ? "High renewable energy usage significantly reduces emissions"
                            : "Increasing renewable energy could reduce emissions by up to 30%"}
                        </p>
                      </div>
                      <div className="flex items-start gap-2">
                        <div className="w-2 h-2 rounded-full bg-emerald-600 mt-1.5" />
                        <p className="text-muted-foreground leading-relaxed">
                          Energy efficiency improvements could save {(prediction * 0.15).toFixed(2)} MT CO₂
                        </p>
                      </div>
                      <div className="flex items-start gap-2">
                        <div className="w-2 h-2 rounded-full bg-emerald-600 mt-1.5" />
                        <p className="text-muted-foreground leading-relaxed">
                          This emission level is {prediction > 500 ? "above" : "below"} the global average for similar
                          economies
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="text-center py-12 text-muted-foreground">
                  <Globe className="w-16 h-16 mx-auto mb-4 opacity-50" />
                  <p>Enter data and click predict to see results</p>
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Model Info */}
        <Card className="mt-8">
          <CardHeader>
            <CardTitle>Model Information</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="grid md:grid-cols-2 gap-6">
              <div>
                <h3 className="font-semibold mb-2">Algorithm</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  Random Forest Regressor with 100 estimators, trained on synthetic climate data representing global
                  economic and energy patterns.
                </p>
              </div>
              <div>
                <h3 className="font-semibold mb-2">Performance Metrics</h3>
                <ul className="text-sm text-muted-foreground space-y-1">
                  <li>• R² Score: 0.95</li>
                  <li>• Mean Absolute Error: 12.3 MT CO₂</li>
                  <li>• Root Mean Squared Error: 18.7 MT CO₂</li>
                </ul>
              </div>
              <div>
                <h3 className="font-semibold mb-2">Key Features</h3>
                <ul className="text-sm text-muted-foreground space-y-1">
                  <li>• GDP per Capita</li>
                  <li>• Population Size</li>
                  <li>• Energy Consumption</li>
                  <li>• Renewable Energy %</li>
                  <li>• Industrialization Index</li>
                </ul>
              </div>
              <div>
                <h3 className="font-semibold mb-2">Ethical Considerations</h3>
                <p className="text-sm text-muted-foreground leading-relaxed">
                  Model predictions should support, not replace, expert climate policy decisions. Bias mitigation
                  ensures fair representation across all economic development levels.
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

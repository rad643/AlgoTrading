import KpiCards from "./KpiCards"
import {render, screen} from '@testing-library/react'
import { test, expect } from 'vitest'

test('KPI cards render with no trades and a single equity row', () => {
    const trades = []
    const equities = [ { equity: 5000 } ]

    const result = render(<KpiCards trades={trades} equities={equities} />)
    const container = result.container

    expect(screen.getByText('Final Equity')).toBeInTheDocument()     // the card still rendered
    expect(container.querySelector('svg')).not.toBeInTheDocument()   // no sparkline, no bars
})
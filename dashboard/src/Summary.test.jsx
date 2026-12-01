import {render, screen} from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import Summary from './Summary'
import { test, expect, vi } from 'vitest'

const summaries = [
    { id: 1, ticker: "Apple" },
    { id: 2, ticker: "Microsoft" },
]

test('filter Summary rows by ticker', async () => {

    render(<Summary summaries={summaries}/> )

    const input = screen.getByPlaceholderText("Filter by ticker")

    await userEvent.type(input, "Apple")

    expect(screen.getByText('Apple')).toBeInTheDocument()
    expect(screen.queryByText('Microsoft')).not.toBeInTheDocument()
    expect(screen.getAllByRole('row')).toHaveLength(2)
})


test('Clicking a Summary row calls every fetch with that row`s id', async () => {

    const onSelectRun = vi.fn()

    render(<Summary summaries={summaries} 
                    onSelectRun={onSelectRun} />)

    await userEvent.click(screen.getAllByRole("row")[1])

    expect(onSelectRun).toHaveBeenCalledWith(summaries[0], 0)
    
} )
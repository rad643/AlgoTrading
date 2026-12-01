import {render, screen} from '@testing-library/react'
import Dashboard from './Dashboard'
import { test, expect, vi } from 'vitest'

test('displays a network error when fetch fails', async () => {

    const fetchMock = vi.fn().mockRejectedValue(
        new Error('Network error')
    )

    vi.stubGlobal('fetch', fetchMock ) // replaces global `fetch()` with the mock

    render(<Dashboard />)

    expect(
        await screen.findByText('A network error was encountered')
    ).toBeInTheDocument()

    vi.unstubAllGlobals() // give global `fetch()` back its original value
} )
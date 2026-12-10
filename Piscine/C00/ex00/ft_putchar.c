/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_putchar.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: hde-albu <hde-albu@student.42porto.com>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/01/28 20:57:42 by hde-albu          #+#    #+#             */
/*   Updated: 2026/01/29 19:04:10 by hde-albu         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

// void ft_putchar(char c);

// int main () {

//     ft_putchar('H');

//     return 0;
// }

void	ft_putchar(char c)
{
	write(1, &c, 1);
}

//cc  -Wall -Wextra -Werror 